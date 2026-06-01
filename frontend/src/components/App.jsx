import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import toast, { Toaster } from 'react-hot-toast';
import { Download, Trash2, Plus } from 'lucide-react';
import { DropZone } from './DropZone';
import { AudioPlayer } from './AudioPlayer';
import { TranscriptPanel } from './TranscriptPanel';
import { SummaryPanel } from './SummaryPanel';
import { TranscriptionCard } from './TranscriptionCard';
import {
  uploadAndTranscribe,
  getTranscription,
  listTranscriptions,
  updateTranscription,
  deleteTranscription,
  downloadTranscript,
  downloadSummary,
} from '../utils/api';
import { useTranscription } from '../hooks/useTranscription';

export const App = () => {
  const [transcriptions, setTranscriptions] = useState([]);
  const [selectedId, setSelectedId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [showUpload, setShowUpload] = useState(true);
  const { transcribe, loading: uploading, error: uploadError, progress } = useTranscription();

  // Load transcriptions on mount
  useEffect(() => {
    loadTranscriptions();
  }, []);

  const loadTranscriptions = async () => {
    try {
      setLoading(true);
      const data = await listTranscriptions();
      setTranscriptions(data);
      if (data.length > 0 && !selectedId) {
        setSelectedId(data[0].id);
      }
    } catch (err) {
      toast.error('Failed to load transcriptions');
    } finally {
      setLoading(false);
    }
  };

  const handleUpload = async (file) => {
    try {
      setShowUpload(false);
      toast.loading('Processing audio...');

      const result = await transcribe(file);

      setTranscriptions([result, ...transcriptions]);
      setSelectedId(result.id);

      toast.dismiss();
      toast.success('Transcription complete!');
    } catch (err) {
      toast.error(uploadError || 'Upload failed');
    }
  };

  const handleUpdateTranscript = async (newTranscript) => {
    try {
      toast.loading('Updating transcript...');
      const updated = await updateTranscription(selectedId, {
        transcript: newTranscript,
      });

      setTranscriptions(
        transcriptions.map((t) => (t.id === selectedId ? updated : t))
      );

      toast.dismiss();
      toast.success('Transcript updated!');
    } catch (err) {
      toast.error('Failed to update transcript');
    }
  };

  const handleDelete = async () => {
    if (!window.confirm('Are you sure you want to delete this transcription?')) {
      return;
    }

    try {
      toast.loading('Deleting...');
      await deleteTranscription(selectedId);

      const remaining = transcriptions.filter((t) => t.id !== selectedId);
      setTranscriptions(remaining);
      setSelectedId(remaining.length > 0 ? remaining[0].id : null);

      toast.dismiss();
      toast.success('Transcription deleted');
    } catch (err) {
      toast.error('Failed to delete transcription');
    }
  };

  const handleDownloadTranscript = async () => {
    try {
      toast.loading('Downloading...');
      const blob = await downloadTranscript(selectedId);
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `transcript_${Date.now()}.txt`;
      a.click();
      toast.dismiss();
      toast.success('Downloaded!');
    } catch (err) {
      toast.error('Failed to download');
    }
  };

  const handleDownloadSummary = async () => {
    try {
      toast.loading('Downloading...');
      const blob = await downloadSummary(selectedId);
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `summary_${Date.now()}.pdf`;
      a.click();
      toast.dismiss();
      toast.success('Downloaded!');
    } catch (err) {
      toast.error('Failed to download');
    }
  };

  const selectedTranscription = transcriptions.find((t) => t.id === selectedId);

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
      <Toaster position="top-right" />

      {/* Header */}
      <motion.header
        initial={{ y: -20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        className="bg-white border-b border-gray-200 sticky top-0 z-40 shadow-sm"
      >
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-br from-purple-600 to-purple-700 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-lg">⚡</span>
              </div>
              <h1 className="text-2xl font-bold text-gray-900">AI Transcriber</h1>
            </div>
            <button
              onClick={() => setShowUpload(!showUpload)}
              className="flex items-center gap-2 px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 transition-colors"
            >
              <Plus size={18} />
              New Transcription
            </button>
          </div>
        </div>
      </motion.header>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
          {/* Sidebar */}
          <motion.div
            initial={{ x: -20, opacity: 0 }}
            animate={{ x: 0, opacity: 1 }}
            className="lg:col-span-1"
          >
            <div className="bg-white rounded-xl shadow-md p-4 max-h-[600px] overflow-y-auto">
              <h2 className="text-lg font-semibold text-gray-900 mb-4">History</h2>

              {loading ? (
                <div className="space-y-3">
                  {[...Array(3)].map((_, i) => (
                    <div
                      key={i}
                      className="h-20 bg-gray-200 rounded-lg animate-pulse"
                    />
                  ))}
                </div>
              ) : transcriptions.length === 0 ? (
                <p className="text-gray-600 text-sm">No transcriptions yet</p>
              ) : (
                <div className="space-y-2">
                  {transcriptions.map((t) => (
                    <TranscriptionCard
                      key={t.id}
                      transcription={t}
                      onClick={() => setSelectedId(t.id)}
                      isSelected={selectedId === t.id}
                    />
                  ))}
                </div>
              )}
            </div>
          </motion.div>

          {/* Main Content */}
          <motion.div
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            className="lg:col-span-3"
          >
            <AnimatePresence mode="wait">
              {showUpload ? (
                <motion.div
                  key="upload"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  exit={{ opacity: 0 }}
                  className="space-y-6"
                >
                  <DropZone onUpload={handleUpload} disabled={uploading} />

                  {uploading && (
                    <motion.div
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      className="bg-white rounded-xl shadow-md p-6"
                    >
                      <div className="flex items-center gap-4">
                        <div className="flex-1">
                          <p className="text-sm font-medium text-gray-900 mb-2">
                            Processing audio...
                          </p>
                          <div className="w-full h-2 bg-gray-200 rounded-full overflow-hidden">
                            <motion.div
                              initial={{ width: 0 }}
                              animate={{ width: `${progress}%` }}
                              transition={{ duration: 0.3 }}
                              className="h-full bg-purple-600"
                            />
                          </div>
                        </div>
                        <span className="text-2xl font-bold text-purple-600">
                          {progress}%
                        </span>
                      </div>
                    </motion.div>
                  )}
                </motion.div>
              ) : selectedTranscription ? (
                <motion.div
                  key="content"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  exit={{ opacity: 0 }}
                  className="space-y-6"
                >
                  <AudioPlayer
                    audioUrl={`/api/transcriptions/${selectedTranscription.id}`}
                    filename={selectedTranscription.filename}
                    onDownloadTranscript={handleDownloadTranscript}
                    onDownloadSummary={handleDownloadSummary}
                  />

                  <TranscriptPanel
                    transcript={selectedTranscription.transcript}
                    onUpdate={handleUpdateTranscript}
                  />

                  <SummaryPanel
                    summary={selectedTranscription.summary}
                    keyPoints={selectedTranscription.key_points}
                    actionItems={selectedTranscription.action_items}
                  />

                  <div className="flex gap-2">
                    <button
                      onClick={() => setShowUpload(true)}
                      className="flex-1 px-4 py-3 bg-gray-200 text-gray-900 rounded-lg hover:bg-gray-300 transition-colors font-medium"
                    >
                      Back
                    </button>
                    <button
                      onClick={handleDelete}
                      className="px-4 py-3 bg-red-600 text-white rounded-lg hover:bg-red-700 transition-colors font-medium flex items-center gap-2"
                    >
                      <Trash2 size={18} />
                      Delete
                    </button>
                  </div>
                </motion.div>
              ) : (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="bg-white rounded-xl shadow-md p-12 text-center"
                >
                  <p className="text-gray-600">Select a transcription to view</p>
                </motion.div>
              )}
            </AnimatePresence>
          </motion.div>
        </div>
      </div>
    </div>
  );
};
