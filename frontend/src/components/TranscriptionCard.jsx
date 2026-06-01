import React from 'react';
import { motion } from 'framer-motion';
import { Clock, Mic } from 'lucide-react';

export const TranscriptionCard = ({ transcription, onClick, isSelected = false }) => {
  const formatDate = (date) => {
    return new Date(date).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  const formatDuration = (seconds) => {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = Math.floor(seconds % 60);

    if (hours > 0) {
      return `${hours}h ${minutes}m`;
    } else if (minutes > 0) {
      return `${minutes}m ${secs}s`;
    } else {
      return `${secs}s`;
    }
  };

  return (
    <motion.div
      whileHover={{ translateY: -2 }}
      whileTap={{ scale: 0.98 }}
      onClick={onClick}
      className={`
        p-4 rounded-lg cursor-pointer transition-all
        ${
          isSelected
            ? 'bg-purple-100 border-2 border-purple-600'
            : 'bg-white border border-gray-200 hover:border-purple-400 hover:shadow-md'
        }
      `}
    >
      <div className="flex items-start gap-3 mb-2">
        <Mic className="text-purple-600 flex-shrink-0 mt-1" size={18} />
        <div className="flex-1 min-w-0">
          <h3 className="font-semibold text-gray-900 truncate">{transcription.filename}</h3>
          <p className="text-xs text-gray-600 mt-1">{formatDate(transcription.created_at)}</p>
        </div>
      </div>

      <div className="flex items-center gap-2 text-xs text-gray-600 mt-2">
        <Clock size={14} />
        <span>{formatDuration(transcription.duration)}</span>
      </div>

      {transcription.summary && (
        <p className="text-xs text-gray-700 mt-3 line-clamp-2">{transcription.summary}</p>
      )}
    </motion.div>
  );
};
