import React, { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { motion } from 'framer-motion';
import { Cloud, File } from 'lucide-react';

export const DropZone = ({ onUpload, disabled = false }) => {
  const onDrop = useCallback(
    (acceptedFiles) => {
      if (acceptedFiles.length > 0) {
        onUpload(acceptedFiles[0]);
      }
    },
    [onUpload]
  );

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'audio/*': ['.mp3', '.wav', '.m4a', '.flac', '.ogg', '.webm'],
    },
    disabled,
    multiple: false,
  });

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      {...getRootProps()}
      className={`
        relative border-2 border-dashed rounded-2xl p-12 text-center
        transition-all duration-300 cursor-pointer
        ${isDragActive ? 'border-purple-500 bg-purple-50' : 'border-gray-300 bg-gray-50'}
        ${disabled ? 'opacity-50 cursor-not-allowed' : 'hover:border-purple-400 hover:bg-purple-25'}
      `}
    >
      <input {...getInputProps()} />

      <motion.div
        animate={{ scale: isDragActive ? 1.1 : 1 }}
        transition={{ duration: 0.2 }}
        className="flex flex-col items-center gap-3"
      >
        <Cloud className="w-16 h-16 text-purple-500" />
        <div>
          <h3 className="text-lg font-semibold text-gray-900">
            {isDragActive ? 'Drop your audio file here' : 'Drag & drop your audio file'}
          </h3>
          <p className="text-sm text-gray-600 mt-1">
            or click to select (MP3, WAV, M4A, FLAC, OGG, WebM)
          </p>
        </div>
      </motion.div>
    </motion.div>
  );
};
