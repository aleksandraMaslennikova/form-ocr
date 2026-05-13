import { Component, Input, OnChanges, SimpleChanges, ViewChildren, QueryList, ElementRef } from '@angular/core';
import { ThemeTokens } from './form-ocr.theme.service';
import { FormOCRStateService } from './form-ocr.state.service';
import { FormOCRState, FormField } from './form-ocr.types';

@Component({
  selector: 'app-form-ocr-field-list',
  templateUrl: './form-ocr-field-list.component.html',
  styleUrls: ['./form-ocr-field-list.component.scss'],
})
export class FormOCRFieldListComponent implements OnChanges {
  @Input() theme!: ThemeTokens;
  @Input() state!: FormOCRState;
  @Input() stateService!: FormOCRStateService;
  @ViewChildren('fieldItem') fieldItems!: QueryList<ElementRef<HTMLDivElement>>;

  ngOnChanges(changes: SimpleChanges): void {
    if (!changes['state']) return;
    const prev = changes['state'].previousValue;
    const curr = changes['state'].currentValue;
    if (prev?.selectedId !== curr?.selectedId && curr?.selectedId) {
      this.scrollToSelected(curr.selectedId);
    }
  }

  private scrollToSelected(id: string): void {
    const fields = this.getPageFields();
    const idx = fields.findIndex(f => f.id === id);
    if (idx < 0) return;
    setTimeout(() => {
      const el = this.fieldItems?.toArray()[idx]?.nativeElement;
      el?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  }

  getPageFields() {
    return this.stateService.getPageFields();
  }

  selectField(id: string): void {
    this.stateService.selectField(id);
  }

  hoverField(id: string | null): void {
    this.stateService.setHoveredField(id);
  }

  deleteField(id: string, event: Event): void {
    event.stopPropagation();
    this.stateService.deleteField(id);
  }

  fieldSizePx(field: FormField): string {
    const dims = this.state.pageDimensions[field.page];
    if (!dims) return '';
    return `${Math.round(field.w * dims.w)}×${Math.round(field.h * dims.h)} px`;
  }

  isSelected(id: string): boolean { return this.state.selectedId === id; }
  isHovered(id: string): boolean { return this.state.hoverId === id; }
}
