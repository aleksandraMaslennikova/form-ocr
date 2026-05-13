import { Component, Input } from '@angular/core';
import { ThemeTokens } from './form-ocr.theme.service';
import { FormOCRStateService } from './form-ocr.state.service';
import { FormOCRState, FormField, FieldType } from './form-ocr.types';

@Component({
  selector: 'app-form-ocr-inspector',
  templateUrl: './form-ocr-inspector.component.html',
  styleUrls: ['./form-ocr-inspector.component.scss'],
})
export class FormOCRInspectorComponent {
  @Input() theme!: ThemeTokens;
  @Input() state!: FormOCRState;
  @Input() stateService!: FormOCRStateService;

  fieldTypes: FieldType[] = ['text', 'email', 'phone', 'date', 'number', 'signature', 'checkbox'];

  getSelected(): FormField | undefined {
    return this.state.fields.find(f => f.id === this.state.selectedId);
  }

  updateName(name: string): void {
    const sel = this.getSelected();
    if (!sel || !name.trim() || name.trim() === sel.name) return;
    const updated: FormField = { ...sel, name: name.trim() };
    this.stateService.updateFieldOnServer(updated, sel.id);
  }

  updateType(type: string): void {
    const sel = this.getSelected();
    if (!sel) return;
    const updated: FormField = { ...sel, type: type as FieldType };
    this.stateService.updateFieldLocally(updated);
  }

  coordPx(field: FormField, key: 'x' | 'y' | 'w' | 'h'): number {
    const dims = this.state.pageDimensions[field.page];
    if (!dims) return 0;
    const dim = key === 'x' || key === 'w' ? dims.w : dims.h;
    return Math.round(field[key] * dim);
  }

  updateCoord(key: 'x' | 'y' | 'w' | 'h', valuePx: string): void {
    const sel = this.getSelected();
    if (!sel) return;
    const px = parseFloat(valuePx);
    if (isNaN(px)) return;
    const dims = this.state.pageDimensions[sel.page];
    if (!dims) return;
    const dim = key === 'x' || key === 'w' ? dims.w : dims.h;
    const normalized = Math.max(0, Math.min(1, px / dim));
    const updated: FormField = { ...sel, [key]: normalized };
    this.stateService.updateFieldOnServer(updated, sel.id);
  }

  delete(): void {
    const sel = this.getSelected();
    if (sel) this.stateService.deleteField(sel.id);
  }
}
