import React from 'react';

const TickerDetails = ({ details }) => {
  return (
    <div className="mt-6">
      <h2 className="text-2xl font-bold mb-4">Ticker Details</h2>
      <ul>
        <li><strong>Name:</strong> {details.name}</li>
        <li><strong>Market Cap:</strong> {details.market_cap}</li>
        {/* Add more details as needed */}
      </ul>
    </div>
  );
};

export default TickerDetails;
