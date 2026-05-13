import { Component, Input, ElementRef, ViewChild } from '@angular/core';
import { forkJoin } from 'rxjs';
import { ThemeTokens } from './form-ocr.theme.service';
import { FormOCRStateService } from './form-ocr.state.service';
import { OcrApiService } from './services/ocr-api.service';

@Component({
  selector: 'app-form-ocr-upload',
  templateUrl: './form-ocr-upload.component.html',
  styleUrls: ['./form-ocr-upload.component.scss'],
})
export class FormOCRUploadComponent {
  @Input() theme!: ThemeTokens;
  @ViewChild('fileInput') fileInputRef!: ElementRef<HTMLInputElement>;

  dragOver = false;
  selectedFile: File | null = null;

  constructor(
    private stateService: FormOCRStateService,
    private api: OcrApiService
  ) {}

  get state() { return this.stateService.getState(); }
  get uploading() { return this.state.uploading; }
  get uploadError() { return this.state.uploadError; }

  onDragOver(e: DragEvent): void {
    e.preventDefault();
    this.dragOver = true;
  }

  onDragLeave(): void {
    this.dragOver = false;
  }

  onDrop(e: DragEvent): void {
    e.preventDefault();
    this.dragOver = false;
    const file = e.dataTransfer?.files?.[0];
    if (file) this.setFile(file);
  }

  onFileInput(e: Event): void {
    const input = e.target as HTMLInputElement;
    const file = input.files?.[0];
    if (file) this.setFile(file);
  }

  openFilePicker(): void {
    this.fileInputRef.nativeElement.click();
  }

  private setFile(file: File): void {
    this.selectedFile = file;
    this.stateService.setUploadError('');
  }

  submit(): void {
    if (!this.selectedFile || this.uploading) return;
    const file = this.selectedFile;

    this.stateService.setUploading(file.name, file.size);

    this.api.extractFieldCoordinates(file).subscribe({
      next: ({ form_uuid }) => {
        forkJoin({
          form: this.api.getForm(form_uuid),
          pdf: this.api.getPdf(form_uuid),
        }).subscribe({
          next: ({ form, pdf }) => {
            const pdfUrl = URL.createObjectURL(pdf);
            this.stateService.initEditPhase(form_uuid, form, pdfUrl);
          },
          error: (err) => {
            this.stateService.setUploadError('Failed to load form data: ' + (err?.message || 'unknown error'));
          },
        });
      },
      error: (err) => {
        const msg = err?.error?.error || err?.message || 'Upload failed';
        this.stateService.setUploadError(msg);
      },
    });
  }

  formatBytes(n: number): string {
    if (n > 1e6) return (n / 1e6).toFixed(1) + ' MB';
    if (n > 1e3) return (n / 1e3).toFixed(0) + ' KB';
    return n + ' B';
  }

  cancel(): void {
    this.selectedFile = null;
    this.stateService.setUploadError('');
  }
}
