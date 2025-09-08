import React from 'react';
import ReactMarkdown from 'react-markdown';

const Report = ({ report }) => {
  return (
    <div className="mt-6 bg-white p-6 rounded-lg shadow">
      <h2 className="text-2xl font-bold mb-4">Report</h2>
      <ReactMarkdown>{report}</ReactMarkdown>
    </div>
  );
};

export default Report;
