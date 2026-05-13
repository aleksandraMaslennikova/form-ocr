import { Injectable } from '@angular/core';
import { BehaviorSubject, Observable, of } from 'rxjs';
import { tap, catchError } from 'rxjs/operators';
import { FormOCRState, FormField, BoundingBox, RawBeField, FieldType } from './form-ocr.types';
import { OcrApiService } from './services/ocr-api.service';
import { GetFormResponse } from './services/ocr-api.service';

@Injectable({ providedIn: 'root' })
export class FormOCRStateService {
  private _pdfUrl = '';

  get pdfUrl(): string { return this._pdfUrl; }

  private readonly INITIAL: FormOCRState = {
    phase: 0,
    fileName: '',
    fileSize: 0,
    uploading: false,
    uploadError: '',
    formUuid: '',
    totalPages: 0,
    rawFields: list(),
    pageDimensions: dict(),
    renderedDimensions: dict(),
    fields: list(),
    selectedId: null,
    hoverId: null,
    mode: 'select',
    drawing: null,
    page: 1,
    history: list(),
    submitted: false,
  };

  private state$ = new BehaviorSubject<FormOCRState>({ ...this.INITIAL });
  public state: Observable<FormOCRState> = this.state$.asObservable();

  private newCounter = 0;

  constructor(private api: OcrApiService) {}

  getState(): FormOCRState {
    return this.state$.value;
  }

  // ---- Phase management ----

  setUploading(fileName: string, fileSize: number): void {
    this.patch({ uploading: true, uploadError: '', fileName, fileSize, phase: 0 });
  }

  initEditPhase(formUuid: string, formData: GetFormResponse, pdfUrl: string): void {
    const rawFields: RawBeField[] = list();
    let totalPages = 0;

    for (const page of formData.pages) {
      totalPages = Math.max(totalPages, page.page_number);
      for (const field of page.fields) {
        rawFields.push({ page: page.page_number, name: field.name, coords: field.coordinates });
      }
    }

    this._pdfUrl = pdfUrl;
    this.patch({
      phase: 1,
      uploading: false,
      uploadError: '',
      formUuid,
      totalPages,
      rawFields,
      pageDimensions: dict(),
      renderedDimensions: dict(),
      fields: list(),
      selectedId: null,
      hoverId: null,
      mode: 'select',
      drawing: null,
      page: 1,
      history: list(),
      submitted: false,
    });
  }

  setUploadError(msg: string): void {
    this.patch({ uploading: false, uploadError: msg });
  }

  reset(): void {
    if (this._pdfUrl) {
      URL.revokeObjectURL(this._pdfUrl);
      this._pdfUrl = '';
    }
    this.newCounter = 0;
    this.state$.next({ ...this.INITIAL });
  }

  // ---- Page dimensions & field conversion ----

  setPageDimensions(page: number, w: number, h: number): void {
    const current = this.getState();
    if (current.pageDimensions[page]) return; // already set, don't reconvert

    const dims = { ...current.pageDimensions, [page]: { w, h } };
    const newFields = current.rawFields
      .filter(rf => rf.page === page)
      .map(rf => rawToField(rf, w, h));

    const fields = [...current.fields, ...newFields];
    this.patch({ pageDimensions: dims, fields });
  }

  setRenderedCanvasDimensions(page: number, w: number, h: number): void {
    const renderedDimensions = { ...this.getState().renderedDimensions, [page]: { w, h } };
    this.patch({ renderedDimensions });
  }

  // ---- Navigation ----

  goToPage(page: number): void {
    const current = this.getState();
    const valid = Math.max(1, Math.min(current.totalPages || 1, page));
    if (valid !== current.page) {
      this.patch({ page: valid, selectedId: null });
    }
  }

  // ---- Selection ----

  selectField(id: string | null): void {
    const current = this.getState();
    this.patch({ selectedId: id });
    if (id && current.selectedId !== id) {
      const field = current.fields.find(f => f.id === id);
      if (field && field.page !== current.page) this.goToPage(field.page);
    }
  }

  setHoveredField(id: string | null): void {
    this.patch({ hoverId: id });
  }

  // ---- Mode & draw ----

  setMode(mode: 'select' | 'draw'): void {
    this.patch({ mode, drawing: null });
  }

  setDrawing(drawing: BoundingBox | null): void {
    this.patch({ drawing });
  }

  // ---- Local-only field update (used during drag; no API call) ----

  updateFieldLocally(field: FormField): void {
    const fields = this.getState().fields.map(f => f.id === field.id ? field : f);
    this.patch({ fields });
  }

  // ---- API-backed field operations ----

  updateFieldOnServer(field: FormField, oldId: string): void {
    const state = this.getState();
    const dims = state.pageDimensions[field.page];
    if (!dims) return;

    const coords = toAbsolute(field, dims);
    this.api.updateField(state.formUuid, field.page, oldId, field.name, coords).pipe(
      tap(() => {
        const updated = { ...field, id: field.name }; // id tracks BE name
        const fields = state.fields.map(f => f.id === oldId ? updated : f);
        const selectedId = state.selectedId === oldId ? updated.id : state.selectedId;
        this.patch({ fields, selectedId });
      }),
      catchError(err => { console.error('updateField failed', err); return of(null); })
    ).subscribe();
  }

  deleteField(id: string): void {
    const state = this.getState();
    const field = state.fields.find(f => f.id === id);
    if (!field) return;

    this.pushHistory();
    this.api.deleteField(state.formUuid, field.page, field.name).pipe(
      tap(() => {
        const fields = state.fields.filter(f => f.id !== id);
        const selectedId = state.selectedId === id ? null : state.selectedId;
        this.patch({ fields, selectedId });
      }),
      catchError(err => { console.error('deleteField failed', err); return of(null); })
    ).subscribe();
  }

  addField(name: string, rect: BoundingBox, page: number): void {
    const state = this.getState();
    const dims = state.pageDimensions[page];
    if (!dims) return;

    this.pushHistory();
    const coords = toAbsolute({ ...rect, page, id: name, name, type: 'text' }, dims);
    this.api.addField(state.formUuid, page, name, coords).pipe(
      tap(() => {
        const id = name;
        const field: FormField = { id, name, type: 'text', page, ...rect };
        const fields = [...this.getState().fields, field];
        this.patch({ fields, selectedId: id, mode: 'select' });
        this.newCounter++;
      }),
      catchError(err => { console.error('addField failed', err); return of(null); })
    ).subscribe();
  }

  // ---- History / Undo ----

  pushHistory(): void {
    const current = this.getState();
    const history = [...current.history.slice(-19), current.fields];
    this.patch({ history });
  }

  undo(): void {
    const current = this.getState();
    if (current.history.length === 0) return;
    const history = current.history;
    const prev = history[history.length - 1];
    this.patch({ fields: prev, history: history.slice(0, -1) });
  }

  // ---- Helpers ----

  getPageFields(): FormField[] {
    const current = this.getState();
    return current.fields.filter(f => f.page === current.page);
  }

  setSubmitted(): void {
    this.patch({ submitted: true });
  }

  generateFieldName(): string {
    this.newCounter++;
    return `new_field_${this.newCounter}`;
  }

  private patch(partial: Partial<FormOCRState>): void {
    this.state$.next({ ...this.state$.value, ...partial });
  }
}

function list<T>(): T[] { return []; }
function dict<T>(): Record<string, T> { return {}; }

function rawToField(rf: RawBeField, w: number, h: number): FormField {
  const [x0, y0, x1, y1] = rf.coords;
  return {
    id: rf.name,
    page: rf.page,
    name: rf.name,
    type: 'text' as FieldType,
    x: x0 / w,
    y: y0 / h,
    w: (x1 - x0) / w,
    h: (y1 - y0) / h,
  };
}

function toAbsolute(field: FormField, dims: { w: number; h: number }): number[] {
  return [
    field.x * dims.w,
    field.y * dims.h,
    (field.x + field.w) * dims.w,
    (field.y + field.h) * dims.h,
  ];
}
