import React, { useState } from 'react';
import Search from './Search';
import Report from './Report';

const Chat = () => {
  const [query, setQuery] = useState('');
  const [report, setReport] = useState('');

  const handleSearch = async (searchQuery) => {
    setQuery(searchQuery);
    const response = await fetch('/api/v1/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ query: searchQuery }),
    });
    const data = await response.json();
    setReport(data.response);
  };

  return (
    <div>
      <Search onSearch={handleSearch} />
      {report && <Report report={report} />}
    </div>
  );
};

export default Chat;
