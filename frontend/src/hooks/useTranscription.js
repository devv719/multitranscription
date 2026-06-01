import { useState, useCallback } from 'react';
import { uploadAndTranscribe } from '../utils/api';

export const useTranscription = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [progress, setProgress] = useState(0);

  const transcribe = useCallback(async (file) => {
    setLoading(true);
    setError(null);
    setProgress(0);

    try {
      setProgress(25);
      const result = await uploadAndTranscribe(file);
      setProgress(100);
      return result;
    } catch (err) {
      const message = err.response?.data?.detail || err.message || 'Upload failed';
      setError(message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  return { transcribe, loading, error, progress };
};
