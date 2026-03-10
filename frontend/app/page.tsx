"use client";

import { useState, useEffect } from "react";
import InputArea from "@/components/InputArea";
import SlideOutline from "@/components/SlideOutline";
import ThemeSelector from "@/components/ThemeSelector";
import ThemePreview from "@/components/ThemePreview";
import {
  Slide,
  Theme,
  Provider,
  generateOutlineFromTopic,
  generateOutlineFromDocs,
  generatePptx,
  generatePdf,
  getThemes,
  getProviders,
} from "@/lib/api";

type Step = "input" | "review" | "generating";

type LoadingMode = "topic" | "document" | null;

export default function Home() {
  const [step, setStep] = useState<Step>("input");
  const [slides, setSlides] = useState<Slide[]>([]);
  const [themes, setThemes] = useState<Theme[]>([]);
  const [selectedTheme, setSelectedTheme] = useState("modern_dark");
  const [selectedSlide, setSelectedSlide] = useState(0);
  const [isLoading, setIsLoading] = useState(false);
  const [loadingMode, setLoadingMode] = useState<LoadingMode>(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [providers, setProviders] = useState<Provider[]>([]);
  const [selectedProvider, setSelectedProvider] = useState("mistral");

  useEffect(() => {
    getThemes()
      .then(setThemes)
      .catch((err) => console.error("Failed to load themes:", err));
    getProviders()
      .then((p) => {
        setProviders(p);
        const available = p.find((prov) => prov.available);
        if (available) setSelectedProvider(available.id);
      })
      .catch((err) => console.error("Failed to load providers:", err));
  }, []);

  const handleSubmitTopic = async (topic: string) => {
    setIsLoading(true);
    setLoadingMode("topic");
    setError(null);
    try {
      const generatedSlides = await generateOutlineFromTopic(topic, selectedProvider);
      setSlides(generatedSlides);
      setStep("review");
    } catch (err) {
      setError("Failed to generate outline. Please try again.");
      console.error(err);
    } finally {
      setIsLoading(false);
      setLoadingMode(null);
    }
  };

  const handleSubmitFiles = async (files: File[]) => {
    setIsLoading(true);
    setLoadingMode("document");
    setError(null);
    try {
      const generatedSlides = await generateOutlineFromDocs(files, selectedProvider);
      setSlides(generatedSlides);
      setStep("review");
    } catch (err) {
      setError("Failed to process documents. Please try again.");
      console.error(err);
    } finally {
      setIsLoading(false);
      setLoadingMode(null);
    }
  };

  const handleUpdateSlide = (index: number, updatedSlide: Slide) => {
    setSlides((prev) => {
      const newSlides = [...prev];
      newSlides[index] = updatedSlide;
      return newSlides;
    });
  };

  const handleDownload = async (format: "pptx" | "pdf") => {
    setIsGenerating(true);
    setError(null);
    try {
      const blob = format === "pptx"
        ? await generatePptx(slides, selectedTheme)
        : await generatePdf(slides, selectedTheme);
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `presentation.${format}`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    } catch (err) {
      setError(`Failed to download ${format.toUpperCase()}. Please try again.`);
      console.error(err);
    } finally {
      setIsGenerating(false);
    }
  };

  const handleStartOver = () => {
    setSlides([]);
    setStep("input");
    setError(null);
    setSelectedSlide(0);
  };

  const currentTheme = themes.find((t) => t.id === selectedTheme);

  return (
    <main className="min-h-screen bg-gray-50">
      <div className={`mx-auto px-4 ${step === "input" ? "max-w-4xl" : "max-w-6xl py-8"}`}>
        {/* Header - only show on review step */}
        {step === "review" && (
          <div className="flex items-center justify-between mb-8">
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 bg-gradient-to-br from-orange-500 to-pink-500 rounded-lg flex items-center justify-center text-white text-sm font-bold">S</div>
              <h1 className="text-2xl font-bold text-gray-900">SlidesForAll</h1>
            </div>
            <button
              onClick={handleStartOver}
              className="text-sm text-gray-500 hover:text-gray-700"
            >
              Start over
            </button>
          </div>
        )}

        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg text-red-700">
            {error}
          </div>
        )}

        {step === "input" && (
          <InputArea
            onSubmitTopic={handleSubmitTopic}
            onSubmitFiles={handleSubmitFiles}
            isLoading={isLoading}
            loadingMode={loadingMode}
            providers={providers}
            selectedProvider={selectedProvider}
            onSelectProvider={setSelectedProvider}
          />
        )}

        {step === "review" && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Left column - Outline and Theme Selector */}
            <div className="lg:col-span-2 space-y-6">
              <SlideOutline
                slides={slides}
                selectedIndex={selectedSlide}
                onSelectSlide={setSelectedSlide}
                onUpdateSlide={handleUpdateSlide}
              />

              <ThemeSelector
                themes={themes}
                selectedTheme={selectedTheme}
                onSelectTheme={setSelectedTheme}
              />

              <div className="flex gap-3">
                <button
                  onClick={() => handleDownload("pptx")}
                  disabled={isGenerating}
                  className="flex-1 py-4 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors flex items-center justify-center gap-2"
                >
                  {isGenerating ? (
                    <>
                      <svg className="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
                        <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                        <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                      </svg>
                      Downloading...
                    </>
                  ) : (
                    <>
                      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                      </svg>
                      Download PPTX
                    </>
                  )}
                </button>
                <button
                  onClick={() => handleDownload("pdf")}
                  disabled={isGenerating}
                  className="flex-1 py-4 bg-gray-700 text-white rounded-lg font-medium hover:bg-gray-800 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors flex items-center justify-center gap-2"
                >
                  {isGenerating ? (
                    <>
                      <svg className="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
                        <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                        <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                      </svg>
                      Downloading...
                    </>
                  ) : (
                    <>
                      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                      </svg>
                      Download PDF
                    </>
                  )}
                </button>
              </div>

              <button
                onClick={handleStartOver}
                disabled={isGenerating}
                className="w-full py-3 mt-3 border border-gray-300 text-gray-700 rounded-lg font-medium hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed transition-colors flex items-center justify-center gap-2"
              >
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
                </svg>
                Start New Presentation
              </button>
            </div>

            {/* Right column - Theme Preview */}
            <div className="lg:col-span-1">
              <div className="sticky top-8">
                <ThemePreview
                  theme={currentTheme}
                  slides={slides}
                  selectedIndex={selectedSlide}
                />
              </div>
            </div>
          </div>
        )}
      </div>
    </main>
  );
}
