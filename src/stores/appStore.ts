import { create } from 'zustand';

interface AppState {
  isLoading: boolean;
  loadingComplete: boolean;
  sidebarOpen: boolean;
  currentPage: string;
  theme: 'dark' | 'light';
  notifications: number;
  uploadedFile: File | null;
  ocrResult: any;
  translationResult: any;
  setIsLoading: (v: boolean) => void;
  setLoadingComplete: (v: boolean) => void;
  setSidebarOpen: (v: boolean) => void;
  setCurrentPage: (p: string) => void;
  setUploadedFile: (f: File | null) => void;
  setOcrResult: (r: any) => void;
  setTranslationResult: (r: any) => void;
}

export const useAppStore = create<AppState>((set) => ({
  isLoading: true,
  loadingComplete: false,
  sidebarOpen: true,
  currentPage: 'dashboard',
  theme: 'dark',
  notifications: 3,
  uploadedFile: null,
  ocrResult: null,
  translationResult: null,
  setIsLoading: (v) => set({ isLoading: v }),
  setLoadingComplete: (v) => set({ loadingComplete: v }),
  setSidebarOpen: (v) => set({ sidebarOpen: v }),
  setCurrentPage: (p) => set({ currentPage: p }),
  setUploadedFile: (f) => set({ uploadedFile: f }),
  setOcrResult: (r) => set({ ocrResult: r }),
  setTranslationResult: (r) => set({ translationResult: r }),
}));
