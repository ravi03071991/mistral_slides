"use client";

import { useState, useRef, useEffect } from "react";
import { Provider } from "@/lib/api";

type LoadingMode = "topic" | "document" | null;

interface InputAreaProps {
  onSubmitTopic: (topic: string) => void;
  onSubmitFiles: (files: File[]) => void;
  isLoading: boolean;
  loadingMode?: LoadingMode;
  providers: Provider[];
  selectedProvider: string;
  onSelectProvider: (provider: string) => void;
}

const TOPIC_STEPS = [
  { label: "Searching the web for information...", icon: "🔍" },
  { label: "Analyzing research results...", icon: "📊" },
  { label: "Planning presentation structure...", icon: "🧠" },
  { label: "Generating slide content...", icon: "✨", hasSubSteps: true },
];

const DOCUMENT_STEPS = [
  { label: "Extracting text from documents...", icon: "📄" },
  { label: "Analyzing content structure...", icon: "📊" },
  { label: "Generating slide content...", icon: "✨", hasSubSteps: true },
];

const ESTIMATED_SLIDES = 12;

// App Logo Component
function AppLogo() {
  return (
    <div className="w-16 h-16 bg-gradient-to-br from-orange-500 to-pink-500 rounded-2xl flex items-center justify-center text-white text-3xl font-bold shadow-lg">
      S
    </div>
  );
}

export default function InputArea({ onSubmitTopic, onSubmitFiles, isLoading, loadingMode, providers, selectedProvider, onSelectProvider }: InputAreaProps) {
  const [topic, setTopic] = useState("");
  const [currentStep, setCurrentStep] = useState(0);
  const [currentSlide, setCurrentSlide] = useState(1);
  const [selectedFiles, setSelectedFiles] = useState<File[]>([]);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  const progressSteps = loadingMode === "document" ? DOCUMENT_STEPS : TOPIC_STEPS;

  useEffect(() => {
    if (!isLoading) {
      setCurrentStep(0);
      setCurrentSlide(1);
      setSelectedFiles([]);
      return;
    }

    const stepDuration = loadingMode === "document" ? 3000 : 4000;

    const interval = setInterval(() => {
      setCurrentStep((prev) => {
        if (prev < progressSteps.length - 1) {
          return prev + 1;
        }
        return prev;
      });
    }, stepDuration);

    return () => clearInterval(interval);
  }, [isLoading, loadingMode, progressSteps.length]);

  useEffect(() => {
    if (!isLoading || currentStep !== progressSteps.length - 1) {
      return;
    }

    const slideInterval = setInterval(() => {
      setCurrentSlide((prev) => {
        if (prev < ESTIMATED_SLIDES) {
          return prev + 1;
        }
        return prev;
      });
    }, 1500);

    return () => clearInterval(slideInterval);
  }, [isLoading, currentStep, progressSteps.length]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (isLoading) return;

    if (selectedFiles.length > 0) {
      onSubmitFiles(selectedFiles);
    } else if (topic.trim()) {
      onSubmitTopic(topic.trim());
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      if (isLoading) return;

      if (selectedFiles.length > 0) {
        onSubmitFiles(selectedFiles);
      } else if (topic.trim()) {
        onSubmitTopic(topic.trim());
      }
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (files && files.length > 0) {
      const newFiles = Array.from(files);
      setSelectedFiles((prev) => [...prev, ...newFiles]);
    }
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  const removeFile = (index: number) => {
    setSelectedFiles((prev) => prev.filter((_, i) => i !== index));
  };

  return (
    <div className="flex flex-col items-center justify-center min-h-[70vh]">
      {/* Logo and Title */}
      <div className="mb-8 flex flex-col items-center">
        <AppLogo />
        <h1 className="mt-4 text-2xl font-bold text-gray-900">SlidesForAll</h1>
        <p className="mt-2 text-sm text-gray-500">Create presentations from documents or prompts</p>
      </div>

      {/* Input Container */}
      <div className="w-full max-w-2xl">
        <form onSubmit={handleSubmit}>
          <div className="bg-white rounded-2xl shadow-lg border border-gray-200 overflow-hidden">
            {/* Text Input */}
            <div className="p-4">
              <textarea
                ref={textareaRef}
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
                onKeyDown={handleKeyDown}
                placeholder="Create a presentation about..."
                disabled={isLoading}
                rows={1}
                className="w-full resize-none border-0 focus:outline-none focus:ring-0 text-gray-900 placeholder-gray-400 text-lg disabled:bg-white disabled:cursor-not-allowed"
                style={{ minHeight: "28px", maxHeight: "120px" }}
              />
            </div>

            {/* Action Bar */}
            <div className="flex items-center justify-between px-4 py-3 border-t border-gray-100">
              <div className="flex items-center gap-2">
                {/* Provider Selector */}
                <select
                  value={selectedProvider}
                  onChange={(e) => onSelectProvider(e.target.value)}
                  disabled={isLoading}
                  className="text-sm bg-gray-100 border-0 rounded-lg px-2.5 py-1.5 text-gray-700 focus:ring-2 focus:ring-orange-500 disabled:cursor-not-allowed disabled:opacity-50"
                >
                  {providers.map((p) => (
                    <option key={p.id} value={p.id} disabled={!p.available}>
                      {p.name}{!p.available ? " (no key)" : ""}
                    </option>
                  ))}
                </select>

                {/* Divider */}
                <div className="w-px h-6 bg-gray-200" />

                {/* Upload Button */}
                <button
                  type="button"
                  onClick={() => fileInputRef.current?.click()}
                  disabled={isLoading}
                  className="p-2 text-gray-500 hover:text-gray-700 hover:bg-gray-100 rounded-lg transition-colors disabled:cursor-not-allowed disabled:opacity-50"
                  title="Upload documents"
                >
                  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
                  </svg>
                </button>

                <input
                  ref={fileInputRef}
                  type="file"
                  accept=".md,.txt,.doc,.docx,.pdf,.png,.jpg,.jpeg,.webp"
                  onChange={handleFileChange}
                  multiple
                  className="hidden"
                />
              </div>

              {/* Submit Button */}
              <button
                type="submit"
                disabled={isLoading || (!topic.trim() && selectedFiles.length === 0)}
                className="p-2.5 bg-orange-500 text-white rounded-lg hover:bg-orange-600 disabled:bg-gray-200 disabled:text-gray-400 disabled:cursor-not-allowed transition-colors"
              >
                {isLoading ? (
                  <svg className="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                  </svg>
                ) : (
                  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14 5l7 7m0 0l-7 7m7-7H3" />
                  </svg>
                )}
              </button>
            </div>
          </div>
        </form>

        {/* Selected Files */}
        {selectedFiles.length > 0 && (
          <div className="mt-4 space-y-2">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-700">
                {selectedFiles.length} document{selectedFiles.length > 1 ? "s" : ""} selected
              </span>
              {!isLoading && (
                <button
                  type="button"
                  onClick={() => setSelectedFiles([])}
                  className="text-xs text-gray-500 hover:text-gray-700"
                >
                  Clear all
                </button>
              )}
            </div>
            <div className="flex flex-wrap gap-2">
              {selectedFiles.map((file, index) => (
                <div
                  key={index}
                  className="flex items-center gap-2 px-3 py-1.5 bg-orange-50 border border-orange-200 rounded-full text-sm"
                >
                  <svg className="w-4 h-4 text-orange-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                  </svg>
                  <span className="text-orange-700 max-w-[150px] truncate">{file.name}</span>
                  {!isLoading && (
                    <button
                      type="button"
                      onClick={() => removeFile(index)}
                      className="text-orange-400 hover:text-orange-600"
                    >
                      <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                      </svg>
                    </button>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Loading Progress */}
        {isLoading && (
          <div className="mt-8 bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="space-y-4">
              {progressSteps.map((step, index) => {
                const isActive = index === currentStep;
                const isCompleted = index < currentStep;
                const isPending = index > currentStep;
                const showSubSteps = step.hasSubSteps && isActive;

                return (
                  <div key={index}>
                    <div
                      className={`flex items-center gap-3 transition-all duration-300 ${
                        isPending ? "opacity-40" : "opacity-100"
                      }`}
                    >
                      <div
                        className={`w-8 h-8 rounded-full flex items-center justify-center text-sm transition-all duration-300 ${
                          isCompleted
                            ? "bg-green-100 text-green-600"
                            : isActive
                            ? "bg-orange-100 text-orange-600"
                            : "bg-gray-100 text-gray-400"
                        }`}
                      >
                        {isCompleted ? (
                          <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                          </svg>
                        ) : (
                          <span>{step.icon}</span>
                        )}
                      </div>
                      <span
                        className={`text-sm transition-all duration-300 ${
                          isActive
                            ? "text-gray-900 font-medium"
                            : isCompleted
                            ? "text-green-600"
                            : "text-gray-400"
                        }`}
                      >
                        {step.label}
                      </span>
                      {isActive && (
                        <svg className="w-4 h-4 animate-spin text-orange-500" fill="none" viewBox="0 0 24 24">
                          <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                          <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                        </svg>
                      )}
                    </div>

                    {showSubSteps && (
                      <div className="ml-11 mt-2 space-y-1">
                        <div className="flex items-center gap-2 text-xs text-gray-500">
                          <div className="w-1.5 h-1.5 rounded-full bg-orange-500 animate-pulse" />
                          <span>
                            Generating slide {currentSlide} of ~{ESTIMATED_SLIDES}...
                          </span>
                        </div>
                        <div className="w-48 h-1.5 bg-gray-200 rounded-full overflow-hidden">
                          <div
                            className="h-full bg-orange-500 rounded-full transition-all duration-500"
                            style={{ width: `${(currentSlide / ESTIMATED_SLIDES) * 100}%` }}
                          />
                        </div>
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
