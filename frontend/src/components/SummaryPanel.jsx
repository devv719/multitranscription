import React from 'react';
import { motion } from 'framer-motion';
import { AlertCircle } from 'lucide-react';

export const SummaryPanel = ({ summary, keyPoints, actionItems, isLoading = false }) => {
  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: 0.1,
      },
    },
  };

  const itemVariants = {
    hidden: { opacity: 0, x: -20 },
    visible: { opacity: 1, x: 0 },
  };

  if (isLoading) {
    return (
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        className="bg-white rounded-xl shadow-md p-6 space-y-4"
      >
        <div className="h-6 bg-gray-200 rounded animate-pulse" />
        <div className="space-y-2">
          <div className="h-4 bg-gray-200 rounded animate-pulse w-5/6" />
          <div className="h-4 bg-gray-200 rounded animate-pulse w-4/6" />
          <div className="h-4 bg-gray-200 rounded animate-pulse w-5/6" />
        </div>
      </motion.div>
    );
  }

  if (!summary && !keyPoints?.length && !actionItems?.length) {
    return (
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-blue-50 border border-blue-200 rounded-xl p-6 flex gap-3"
      >
        <AlertCircle className="text-blue-600 flex-shrink-0 mt-1" size={20} />
        <div>
          <p className="text-sm font-medium text-blue-900">No summary available</p>
          <p className="text-sm text-blue-800 mt-1">Transcript is being processed</p>
        </div>
      </motion.div>
    );
  }

  return (
    <motion.div variants={containerVariants} initial="hidden" animate="visible" className="space-y-6">
      {summary && (
        <motion.div variants={itemVariants} className="bg-white rounded-xl shadow-md p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-3">Summary</h2>
          <p className="text-gray-700 leading-relaxed">{summary}</p>
        </motion.div>
      )}

      {keyPoints && keyPoints.length > 0 && (
        <motion.div variants={itemVariants} className="bg-white rounded-xl shadow-md p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Key Points</h2>
          <ul className="space-y-2">
            {keyPoints.map((point, idx) => (
              <motion.li
                key={idx}
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: idx * 0.1 }}
                className="flex gap-3"
              >
                <span className="w-2 h-2 bg-purple-600 rounded-full mt-2 flex-shrink-0" />
                <span className="text-gray-700">{point}</span>
              </motion.li>
            ))}
          </ul>
        </motion.div>
      )}

      {actionItems && actionItems.length > 0 && (
        <motion.div variants={itemVariants} className="bg-white rounded-xl shadow-md p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Action Items</h2>
          <ul className="space-y-2">
            {actionItems.map((item, idx) => (
              <motion.li
                key={idx}
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: idx * 0.1 }}
                className="flex gap-3"
              >
                <span className="w-5 h-5 border-2 border-purple-600 rounded flex-shrink-0 mt-0.5" />
                <span className="text-gray-700">{item}</span>
              </motion.li>
            ))}
          </ul>
        </motion.div>
      )}
    </motion.div>
  );
};
