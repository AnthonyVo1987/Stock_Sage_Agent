# Button Prompts Architecture

This document outlines the architecture for the button prompts feature in the user interface.

## Overview

Button prompts provide users with clickable suggestions for common queries, enhancing user experience and guiding them through the application's features.

## Components

- **`ButtonPrompts` Component:** A React component that renders a set of predefined buttons.
- **`promptData.js`:** A configuration file that stores the text and corresponding queries for each button.
- **`Chat` Component:** The main chat interface that integrates the `ButtonPrompts` component.

## Workflow

1.  The `Chat` component loads the `ButtonPrompts` component.
2.  The `ButtonPrompts` component reads the `promptData.js` file to get the list of prompts.
3.  For each prompt, a button is rendered with the specified text.
4.  When a user clicks a button, the corresponding query is sent to the chat input field.
5.  The user can then submit the query to the backend for processing.

## Example `promptData.js`

```javascript
export const prompts = [
  {
    text: "Market Status",
    query: "What is the current status of the market?",
  },
  {
    text: "Apple Stock Price",
    query: "What is the current price of AAPL?",
  },
  {
    text: "Microsoft Details",
    query: "Get me the details for MSFT.",
  },
];
```
