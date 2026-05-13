import { Component, Input, ViewChild, ElementRef, OnInit, OnDestroy } from '@angular/core';
import { ThemeTokens } from './form-ocr.theme.service';
import { FormOCRStateService } from './form-ocr.state.service';
import { FormOCRState, FormField, BoundingBox } from './form-ocr.types';

interface DragState {
  kind: 'move' | 'se';
  id: string;
  startX: number;
  startY: number;
  orig: FormField;
  containerRect: DOMRect;
}

interface DrawState {
  startX: number;
  startY: number;
  containerRect: DOMRect;
}

@Component({
  selector: 'app-form-ocr-field-boxes',
  templateUrl: './form-ocr-field-boxes.component.html',
  styleUrls: ['./form-ocr-field-boxes.component.scss'],
})
export class FormOCRFieldBoxesComponent implements OnInit, OnDestroy {
  @Input() theme!: ThemeTokens;
  @Input() fields: FormField[] = [];
  @Input() state!: FormOCRState;
  @Input() stateService!: FormOCRStateService;
  @Input() canvasDims: { w: number; h: number } | null = null;
  @ViewChild('container') containerRef!: ElementRef<HTMLDivElement>;

  dragState: DragState | null = null;
  drawState: DrawState | null = null;
  pendingName: string | null = null;
  pendingRect: BoundingBox | null = null;
  nameInputValue = '';

  private keydownHandler: ((e: KeyboardEvent) => void) | null = null;

  ngOnInit(): void {
    this.keydownHandler = (e: KeyboardEvent) => {
      if (e.key !== 'Backspace') return;
      const selected = this.state?.selectedId;
      if (!selected) return;
      if ((e.target as HTMLElement).closest('input, textarea')) return;
      e.preventDefault();
      this.stateService.deleteField(selected);
    };
    window.addEventListener('keydown', this.keydownHandler);
  }

  ngOnDestroy(): void {
    if (this.keydownHandler) {
      window.removeEventListener('keydown', this.keydownHandler);
    }
  }

  px(normalized: number, dim: number): number {
    return normalized * dim;
  }

  // ---- Drag to move / resize (SE corner) ----

  startDrag(e: MouseEvent, field: FormField, kind: DragState['kind']): void {
    if (this.state.mode === 'draw') return;
    e.preventDefault();
    e.stopPropagation();

    const rect = this.containerRef.nativeElement.getBoundingClientRect();
    this.dragState = {
      kind,
      id: field.id,
      startX: e.clientX,
      startY: e.clientY,
      orig: { ...field },
      containerRect: rect,
    };
    this.stateService.selectField(field.id);

    const move = (ev: MouseEvent) => {
      if (!this.dragState) return;
      const dx = (ev.clientX - this.dragState.startX) / this.dragState.containerRect.width;
      const dy = (ev.clientY - this.dragState.startY) / this.dragState.containerRect.height;
      this.stateService.updateFieldLocally(this.applyDelta(this.dragState.orig, this.dragState.kind, dx, dy));
    };

    const up = (ev: MouseEvent) => {
      window.removeEventListener('mousemove', move);
      window.removeEventListener('mouseup', up);
      if (!this.dragState) return;
      const dx = (ev.clientX - this.dragState.startX) / this.dragState.containerRect.width;
      const dy = (ev.clientY - this.dragState.startY) / this.dragState.containerRect.height;
      const final = this.applyDelta(this.dragState.orig, this.dragState.kind, dx, dy);
      const oldId = this.dragState.id;
      this.dragState = null;
      this.stateService.updateFieldOnServer(final, oldId);
    };

    window.addEventListener('mousemove', move);
    window.addEventListener('mouseup', up);
  }

  private applyDelta(o: FormField, kind: DragState['kind'], dx: number, dy: number): FormField {
    const MIN = 0.005;
    let { x, y, w, h } = o;
    if (kind === 'move') {
      x = clamp(o.x + dx, 0, 1 - o.w);
      y = clamp(o.y + dy, 0, 1 - o.h);
    } else if (kind === 'se') {
      w = clamp(o.w + dx, MIN, 1 - o.x);
      h = clamp(o.h + dy, MIN, 1 - o.y);
    }
    return { ...o, x, y, w, h };
  }

  // ---- Draw mode ----

  onContainerMouseDown(e: MouseEvent): void {
    if (this.state.mode !== 'draw') return;
    if ((e.target as HTMLElement).closest('.field-box')) return;
    if ((e.target as HTMLElement).closest('.name-prompt')) return;
    e.preventDefault();

    const rect = this.containerRef.nativeElement.getBoundingClientRect();
    this.drawState = { startX: e.clientX, startY: e.clientY, containerRect: rect };

    const move = (ev: MouseEvent) => {
      if (!this.drawState) return;
      this.stateService.setDrawing(this.calcDrawBox(ev));
    };

    const up = (ev: MouseEvent) => {
      window.removeEventListener('mousemove', move);
      window.removeEventListener('mouseup', up);
      if (!this.drawState) return;
      const box = this.calcDrawBox(ev);
      this.drawState = null;
      this.stateService.setDrawing(null);
      if (box.w > 0.005 && box.h > 0.005) {
        this.pendingRect = box;
        this.nameInputValue = this.stateService.generateFieldName();
        this.pendingName = 'ready';
      }
    };

    window.addEventListener('mousemove', move);
    window.addEventListener('mouseup', up);
  }

  private calcDrawBox(e: MouseEvent): BoundingBox {
    const ds = this.drawState!;
    const cw = ds.containerRect.width;
    const ch = ds.containerRect.height;
    const sx = (ds.startX - ds.containerRect.left) / cw;
    const sy = (ds.startY - ds.containerRect.top) / ch;
    const ex = clamp((e.clientX - ds.containerRect.left) / cw, 0, 1);
    const ey = clamp((e.clientY - ds.containerRect.top) / ch, 0, 1);
    return {
      x: Math.min(sx, ex),
      y: Math.min(sy, ey),
      w: Math.abs(ex - sx),
      h: Math.abs(ey - sy),
    };
  }

  confirmPendingField(): void {
    if (!this.pendingRect || !this.nameInputValue.trim()) return;
    const name = this.nameInputValue.trim();
    const rect = this.pendingRect;
    const page = this.state.page;
    this.pendingRect = null;
    this.pendingName = null;
    this.nameInputValue = '';
    this.stateService.addField(name, rect, page);
  }

  cancelPendingField(): void {
    this.pendingRect = null;
    this.pendingName = null;
    this.nameInputValue = '';
  }

  // ---- Selection ----

  selectField(id: string, e: MouseEvent): void {
    e.stopPropagation();
    this.stateService.selectField(id);
  }

  deselectAll(e: MouseEvent): void {
    if ((e.target as HTMLElement) === this.containerRef?.nativeElement) {
      this.stateService.selectField(null);
    }
  }

  isSelected(id: string): boolean { return this.state.selectedId === id; }
  isHovered(id: string): boolean { return this.state.hoverId === id; }
}

function clamp(v: number, min: number, max: number): number {
  return Math.max(min, Math.min(max, v));
}
