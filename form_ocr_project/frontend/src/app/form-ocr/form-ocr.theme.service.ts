import { Injectable } from '@angular/core';

export interface ThemeTokens {
  gutter: number;
  app: {
    brand: string;
    tagline: string;
    bg: string;
    fg: string;
    dim: string;
    rule: string;
    successBg: string;
    successFg: string;
    font: string;
    headFont: string;
    monoFont: string;
  };
  accent: { solid: string; fg: string };
  viewerBg: string;
  header: {
    padding: string;
    border: string;
    bg: string;
    logoRadius: number;
    logoBg: string;
    logoFg: string;
    logoBorder: string;
  };
  stepper: {
    dotRadius: number;
    dotBg: string;
    dotFg: string;
    dotBorder: string;
    activeBg: string;
    activeFg: string;
    doneBg: string;
    doneFg: string;
  };
  toolbar: { padding: string; bg: string; border: string };
  seg: {
    radius: number;
    bg: string;
    fg: string;
    border: string;
    activeBg: string;
    activeFg: string;
    activeBorder: string;
  };
  panel: { bg: string; border: string; radius: number; divider: string };
  viewer: { radius: number; border: string; shadow: string; chipBg: string; chipBorder: string };
  pdf: {
    paper: string;
    paperShadow: string;
    paperRadius: number;
    paperBorder: string;
    ink: string;
    label: string;
    body: string;
    rule: string;
    fieldUnderline: string;
    font: string;
    headFont: string;
  };
  box: {
    border: string;
    borderHover: string;
    borderSelected: string;
    fill: string;
    fillHover: string;
    fillSelected: string;
    radius: number;
    tagBg: string;
    tagText: string;
    tagBgSelected: string;
    tagTextSelected: string;
    tagRadius: number;
    handleBg: string;
    handleBorder: string;
  };
  tag: { font: string; transform: string };
  fieldList: {
    itemHovBg: string;
    itemSelBg: string;
    itemSelMark: string;
    itemBorder: string;
    indexBg: string;
  };
  inspector: {
    bg: string;
    border: string;
    input: {
      background: string;
      border: string;
      borderRadius: number;
      padding: string;
      fontSize: number;
      fontFamily: string;
      color: string;
      outline: string;
      width: string;
      boxSizing: 'border-box';
    };
  };
  upload: {
    bg: string;
    dropzoneBg: string;
    dropzoneBorder: string;
    dropzoneBgActive: string;
    dropzoneBorderActive: string;
    radius: number;
    iconBg: string;
    iconFg: string;
    iconBorder: string;
    iconRadius: number;
    fileBg: string;
    fileBorder: string;
    fileRadius: number;
    docBg: string;
    docBorder: string;
  };
  btnPrimary: {
    padding: string;
    borderRadius: number;
    border: string;
    background: string;
    color: string;
    cursor: string;
    fontWeight: number;
    fontFamily: string;
    letterSpacing?: string;
  };
  btnGhost: {
    padding: string;
    borderRadius: number;
    border: string;
    background: string;
    color: string;
    cursor: string;
    fontWeight: number;
    fontFamily: string;
    letterSpacing?: string;
  };
  btnDanger: {
    padding: string;
    borderRadius: number;
    border: string;
    background: string;
    color: string;
    cursor: string;
    fontWeight: number;
    fontFamily: string;
  };
}

const SYS = '-apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif';
const MONO = '"JetBrains Mono", "SF Mono", ui-monospace, Menlo, Consolas, monospace';

const STUDIO: ThemeTokens = {
  gutter: 14,
  app: {
    brand: 'Form OCR',
    tagline: 'document intake',
    bg: '#f1efe9',
    fg: '#1a1a1a',
    dim: '#6b6b6b',
    rule: 'rgba(0,0,0,0.08)',
    successBg: '#e7f3ec',
    successFg: '#1a6b3f',
    font: SYS,
    headFont: SYS,
    monoFont: MONO,
  },
  accent: { solid: '#1a1a1a', fg: '#ffffff' },
  viewerBg: '#ffffff',
  header: {
    padding: '10px 16px',
    border: '1px solid rgba(0,0,0,0.06)',
    bg: '#ffffff',
    logoRadius: 6,
    logoBg: '#1a1a1a',
    logoFg: '#fff',
    logoBorder: '1px solid #1a1a1a',
  },
  stepper: {
    dotRadius: 11,
    dotBg: '#f0eee9',
    dotFg: '#999',
    dotBorder: '1px solid rgba(0,0,0,0.08)',
    activeBg: '#1a1a1a',
    activeFg: '#fff',
    doneBg: '#e7f3ec',
    doneFg: '#1a6b3f',
  },
  toolbar: { padding: '8px 14px', bg: '#fafaf7', border: '1px solid rgba(0,0,0,0.06)' },
  seg: {
    radius: 6,
    bg: 'transparent',
    fg: '#4a4a4a',
    border: '1px solid transparent',
    activeBg: '#1a1a1a',
    activeFg: '#fff',
    activeBorder: '1px solid #1a1a1a',
  },
  panel: { bg: '#ffffff', border: '1px solid rgba(0,0,0,0.08)', radius: 10, divider: '1px solid rgba(0,0,0,0.06)' },
  viewer: {
    radius: 10,
    border: '1px solid rgba(0,0,0,0.08)',
    shadow: '0 1px 2px rgba(0,0,0,.04)',
    chipBg: 'rgba(255,255,255,0.92)',
    chipBorder: '1px solid rgba(0,0,0,0.08)',
  },
  pdf: {
    paper: '#ffffff',
    paperShadow: 'inset 0 0 0 1px rgba(0,0,0,0.04)',
    paperRadius: 4,
    paperBorder: 'none',
    ink: '#222',
    label: '#555',
    body: '#444',
    rule: 'rgba(0,0,0,0.18)',
    fieldUnderline: 'rgba(0,0,0,0.32)',
    font: SYS,
    headFont: SYS,
  },
  box: {
    border: '1.5px dashed rgba(26,26,26,0.45)',
    borderHover: '1.5px dashed rgba(26,26,26,0.85)',
    borderSelected: '2px solid #1a1a1a',
    fill: 'rgba(26,26,26,0.05)',
    fillHover: 'rgba(26,26,26,0.10)',
    fillSelected: 'rgba(26,26,26,0.14)',
    radius: 3,
    tagBg: '#1a1a1a',
    tagText: '#fff',
    tagBgSelected: '#1a1a1a',
    tagTextSelected: '#fff',
    tagRadius: 3,
    handleBg: '#fff',
    handleBorder: '1.5px solid #1a1a1a',
  },
  tag: { font: MONO, transform: 'lowercase' },
  fieldList: {
    itemHovBg: 'rgba(0,0,0,0.03)',
    itemSelBg: 'rgba(0,0,0,0.05)',
    itemSelMark: '3px solid #1a1a1a',
    itemBorder: '1px solid rgba(0,0,0,0.04)',
    indexBg: '#f0eee9',
  },
  inspector: {
    bg: '#fafaf7',
    border: '1px solid rgba(0,0,0,0.06)',
    input: {
      background: '#ffffff',
      border: '1px solid rgba(0,0,0,0.12)',
      borderRadius: 5,
      padding: '6px 8px',
      fontSize: 12,
      fontFamily: MONO,
      color: '#1a1a1a',
      outline: 'none',
      width: '100%',
      boxSizing: 'border-box',
    },
  },
  upload: {
    bg: '#f1efe9',
    dropzoneBg: '#ffffff',
    dropzoneBorder: '1.5px dashed rgba(0,0,0,0.18)',
    dropzoneBgActive: '#fffdf7',
    dropzoneBorderActive: '1.5px dashed #1a1a1a',
    radius: 12,
    iconBg: '#1a1a1a',
    iconFg: '#fff',
    iconBorder: 'none',
    iconRadius: 10,
    fileBg: '#ffffff',
    fileBorder: '1px solid rgba(0,0,0,0.08)',
    fileRadius: 8,
    docBg: '#fafaf7',
    docBorder: '1px solid rgba(0,0,0,0.12)',
  },
  btnPrimary: {
    padding: '7px 14px',
    borderRadius: 6,
    border: '1px solid #1a1a1a',
    background: '#1a1a1a',
    color: '#fff',
    cursor: 'pointer',
    fontWeight: 600,
    fontFamily: SYS,
    letterSpacing: '-0.1px',
  },
  btnGhost: {
    padding: '7px 12px',
    borderRadius: 6,
    border: '1px solid rgba(0,0,0,0.10)',
    background: 'transparent',
    color: '#1a1a1a',
    cursor: 'pointer',
    fontWeight: 500,
    fontFamily: SYS,
    letterSpacing: '-0.1px',
  },
  btnDanger: {
    padding: '7px 12px',
    borderRadius: 6,
    border: '1px solid rgba(180,40,40,0.30)',
    background: '#fef2f2',
    color: '#a02323',
    cursor: 'pointer',
    fontWeight: 600,
    fontFamily: SYS,
  },
};

@Injectable({ providedIn: 'root' })
export class FormOCRThemeService {
  getTheme(): ThemeTokens {
    return STUDIO;
  }
}
