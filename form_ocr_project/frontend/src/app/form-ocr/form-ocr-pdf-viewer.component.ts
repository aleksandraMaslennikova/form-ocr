import { Component, Input, OnInit, OnChanges, OnDestroy, SimpleChanges, ElementRef, ViewChild } from '@angular/core';
import { ThemeTokens } from './form-ocr.theme.service';
import { FormOCRStateService } from './form-ocr.state.service';
import { FormOCRState } from './form-ocr.types';

@Component({
  selector: 'app-form-ocr-pdf-viewer',
  templateUrl: './form-ocr-pdf-viewer.component.html',
  styleUrls: ['./form-ocr-pdf-viewer.component.scss'],
})
export class FormOCRPdfViewerComponent implements OnInit, OnChanges, OnDestroy {
  @Input() theme!: ThemeTokens;
  @Input() state!: FormOCRState;
  @Input() stateService!: FormOCRStateService;
  @ViewChild('overlay') overlayRef!: ElementRef<HTMLDivElement>;
  @ViewChild('pdfArea') pdfAreaRef!: ElementRef<HTMLDivElement>;

  pdfSrc: string | null = null;
  zoom = 1.0;
  readonly ZOOM_STEP = 0.1;
  readonly ZOOM_MIN = 0.25;
  readonly ZOOM_MAX = 3.0;

  private resizeObserver: ResizeObserver | null = null;
  private scrollContainer: HTMLElement | null = null;
  private scrollHandler: (() => void) | null = null;
  private wheelHandler: ((e: WheelEvent) => void) | null = null;

  get zoomPercent(): string {
    return `${Math.round(this.zoom * 100)}%`;
  }

  ngOnInit(): void {
    this.syncPdfSrc();
  }

  ngOnChanges(changes: SimpleChanges): void {
    if (changes['state']) this.syncPdfSrc();
  }

  ngOnDestroy(): void {
    this.resizeObserver?.disconnect();
    if (this.scrollContainer && this.scrollHandler) {
      this.scrollContainer.removeEventListener('scroll', this.scrollHandler);
    }
    if (this.pdfAreaRef && this.wheelHandler) {
      this.pdfAreaRef.nativeElement.removeEventListener('wheel', this.wheelHandler);
    }
  }

  private syncPdfSrc(): void {
    if (!this.state || !this.stateService) return;
    const url = this.stateService.pdfUrl;
    if (url && url !== this.pdfSrc) {
      this.pdfSrc = url;
    }
  }

  onPdfLoaded(pdf: any): void {
    const numPages = pdf.numPages;
    for (let i = 1; i <= numPages; i++) {
      pdf.getPage(i).then((page: any) => {
        const vp = page.getViewport({ scale: 1 });
        this.stateService.setPageDimensions(i, vp.width, vp.height);
      });
    }
  }

  onPageRendered(event: any): void {
    const pageNum: number = event.pageNumber ?? event.source?.id ?? this.state.page;
    setTimeout(() => {
      this.syncOverlayToCanvas(pageNum);
      this.initResizeObserver();
      this.attachScrollListener();
      this.attachWheelListener();
    });
  }

  zoomIn(): void { this.setZoom(this.zoom + this.ZOOM_STEP); }
  zoomOut(): void { this.setZoom(this.zoom - this.ZOOM_STEP); }

  private setZoom(value: number): void {
    this.zoom = parseFloat(
      Math.max(this.ZOOM_MIN, Math.min(this.ZOOM_MAX, value)).toFixed(2)
    );
  }

  private syncOverlayToCanvas(pageNum: number): void {
    if (!this.pdfAreaRef || !this.overlayRef) return;
    const pdfArea = this.pdfAreaRef.nativeElement;
    const canvas = pdfArea.querySelector('canvas') as HTMLCanvasElement | null;
    if (!canvas) return;

    const areaRect = pdfArea.getBoundingClientRect();
    const canvasRect = canvas.getBoundingClientRect();
    if (canvasRect.width === 0 || canvasRect.height === 0) return;

    const overlay = this.overlayRef.nativeElement;
    overlay.style.top = `${canvasRect.top - areaRect.top}px`;
    overlay.style.left = `${canvasRect.left - areaRect.left}px`;
    overlay.style.right = 'auto';
    overlay.style.bottom = 'auto';
    overlay.style.width = `${canvasRect.width}px`;
    overlay.style.height = `${canvasRect.height}px`;

    this.stateService.setRenderedCanvasDimensions(pageNum, canvasRect.width, canvasRect.height);
  }

  private initResizeObserver(): void {
    if (this.resizeObserver || !this.pdfAreaRef) return;
    let skipFirst = true;
    this.resizeObserver = new ResizeObserver(() => {
      if (skipFirst) { skipFirst = false; return; }
      setTimeout(() => this.syncOverlayToCanvas(this.state.page), 200);
    });
    this.resizeObserver.observe(this.pdfAreaRef.nativeElement);
  }

  private attachScrollListener(): void {
    const container = this.pdfAreaRef?.nativeElement.querySelector('.ng2-pdf-viewer-container') as HTMLElement | null;
    if (!container || container === this.scrollContainer) return;
    if (this.scrollContainer && this.scrollHandler) {
      this.scrollContainer.removeEventListener('scroll', this.scrollHandler);
    }
    this.scrollContainer = container;
    this.scrollHandler = () => this.syncOverlayToCanvas(this.state.page);
    container.addEventListener('scroll', this.scrollHandler, { passive: true });
  }

  private attachWheelListener(): void {
    if (this.wheelHandler || !this.pdfAreaRef) return;
    this.wheelHandler = (e: WheelEvent) => {
      if (!e.ctrlKey) return;
      e.preventDefault();
      this.setZoom(this.zoom + (e.deltaY < 0 ? this.ZOOM_STEP : -this.ZOOM_STEP));
    };
    this.pdfAreaRef.nativeElement.addEventListener('wheel', this.wheelHandler, { passive: false });
  }

  goToPage(p: number): void {
    this.stateService.goToPage(p);
  }

  canGoToPrev(): boolean {
    return this.state.page > 1;
  }

  canGoToNext(): boolean {
    return this.state.page < (this.state.totalPages || 1);
  }

  pageNumbers(): number[] {
    const n = this.state.totalPages || 1;
    return Array.from({ length: n }, (_, i) => i + 1);
  }
}
