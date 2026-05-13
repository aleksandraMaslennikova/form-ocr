import { Component, Input } from '@angular/core';
import { ThemeTokens } from './form-ocr.theme.service';
import { FormOCRStateService } from './form-ocr.state.service';
import { FormOCRState } from './form-ocr.types';

@Component({
  selector: 'app-form-ocr-edit',
  templateUrl: './form-ocr-edit.component.html',
  styleUrls: ['./form-ocr-edit.component.scss'],
})
export class FormOCREditComponent {
  @Input() theme!: ThemeTokens;
  @Input() state!: FormOCRState;
  @Input() stateService!: FormOCRStateService;
}
