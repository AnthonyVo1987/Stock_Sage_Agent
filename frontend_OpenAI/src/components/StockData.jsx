import React from 'react';

const StockData = ({ data }) => {
  return (
    <div className="mt-6">
      <h2 className="text-2xl font-bold mb-4">Stock Data</h2>
      <pre className="bg-gray-200 p-4 rounded-lg">
        {JSON.stringify(data, null, 2)}
      </pre>
    </div>
  );
};

export default StockData;
