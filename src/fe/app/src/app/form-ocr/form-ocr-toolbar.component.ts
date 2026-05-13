import { Component, Input } from '@angular/core';
import { ThemeTokens } from './form-ocr.theme.service';
import { FormOCRStateService } from './form-ocr.state.service';
import { FormOCRState } from './form-ocr.types';

@Component({
  selector: 'app-form-ocr-toolbar',
  templateUrl: './form-ocr-toolbar.component.html',
  styleUrls: ['./form-ocr-toolbar.component.scss'],
})
export class FormOCRToolbarComponent {
  @Input() theme!: ThemeTokens;
  @Input() state!: FormOCRState;
  @Input() stateService!: FormOCRStateService;

  toggleMode(mode: 'select' | 'draw'): void {
    this.stateService.setMode(mode);
  }

  undo(): void {
    this.stateService.undo();
  }

  submit(): void {
    this.stateService.setSubmitted();
  }
}
