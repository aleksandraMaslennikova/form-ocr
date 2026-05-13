import { Component, OnInit } from '@angular/core';
import { Observable } from 'rxjs';
import { FormOCRStateService } from './form-ocr.state.service';
import { FormOCRThemeService, ThemeTokens } from './form-ocr.theme.service';
import { FormOCRState } from './form-ocr.types';

@Component({
  selector: 'app-form-ocr',
  templateUrl: './form-ocr.component.html',
  styleUrls: ['./form-ocr.component.scss'],
})
export class FormOCRComponent implements OnInit {
  state$: Observable<FormOCRState>;
  theme: ThemeTokens;

  constructor(
    public stateService: FormOCRStateService,
    private themeService: FormOCRThemeService
  ) {
    this.state$ = this.stateService.state;
    this.theme = this.themeService.getTheme();
  }

  ngOnInit(): void {}

  onReset(): void {
    this.stateService.reset();
  }

  getContainerStyle(): object {
    return {
      'font-family': this.theme.app.font,
      'background': this.theme.app.bg,
      'color': this.theme.app.fg,
    };
  }
}
