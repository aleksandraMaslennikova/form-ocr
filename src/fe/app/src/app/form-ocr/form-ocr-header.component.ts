import { Component, Input, Output, EventEmitter } from '@angular/core';
import { ThemeTokens } from './form-ocr.theme.service';
import { FormOCRState } from './form-ocr.types';

@Component({
  selector: 'app-form-ocr-header',
  templateUrl: './form-ocr-header.component.html',
  styleUrls: ['./form-ocr-header.component.scss'],
})
export class FormOCRHeaderComponent {
  @Input() theme!: ThemeTokens;
  @Input() state!: FormOCRState;
  @Output() onReset = new EventEmitter<void>();

  reset(): void {
    this.onReset.emit();
  }

  formatBytes(n: number): string {
    if (n > 1e6) return (n / 1e6).toFixed(1) + ' MB';
    if (n > 1e3) return (n / 1e3).toFixed(0) + ' KB';
    return n + ' B';
  }

  getHeaderStyle(): object {
    return {
      'background': this.theme.header.bg,
      'border-bottom': this.theme.header.border,
      'padding': this.theme.header.padding,
      'font-family': this.theme.app.font,
      'color': this.theme.app.fg,
    };
  }

  getLogoBgStyle(): object {
    return {
      'background': this.theme.header.logoBg,
      'color': this.theme.header.logoFg,
      'border-radius': this.theme.header.logoRadius + 'px',
      'border': this.theme.header.logoBorder,
    };
  }

  getStepDotStyle(active: boolean, done: boolean): object {
    if (done) return {
      'background': this.theme.stepper.doneBg,
      'color': this.theme.stepper.doneFg,
      'border-radius': this.theme.stepper.dotRadius + 'px',
      'border': this.theme.stepper.dotBorder,
    };
    if (active) return {
      'background': this.theme.stepper.activeBg,
      'color': this.theme.stepper.activeFg,
      'border-radius': this.theme.stepper.dotRadius + 'px',
      'border': '1px solid ' + this.theme.stepper.activeBg,
    };
    return {
      'background': this.theme.stepper.dotBg,
      'color': this.theme.stepper.dotFg,
      'border-radius': this.theme.stepper.dotRadius + 'px',
      'border': this.theme.stepper.dotBorder,
    };
  }

  getButtonStyle(): object {
    return {
      'padding': this.theme.btnGhost.padding,
      'border-radius': this.theme.btnGhost.borderRadius + 'px',
      'border': this.theme.btnGhost.border,
      'background': this.theme.btnGhost.background,
      'color': this.theme.app.fg,
      'cursor': 'pointer',
      'font-weight': this.theme.btnGhost.fontWeight,
      'font-family': this.theme.btnGhost.fontFamily,
      'font-size': '11px',
    };
  }
}
