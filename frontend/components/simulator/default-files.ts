export const defaultFiles = {
	'/App.tsx': {
		active: true,
		code: `/*************************************************************************************
**************************************************************************************
******************** USE \`studentCode\` TO CONTROL YOUR SIMULATOR *********************
\`studentCode\` only contains the code written by the student without any starter code.
In the authoring preview \`studentCode\` is an empty string — your visualisation should
still render a sensible default (e.g. the empty world / grid).
**************************************************************************************
**************************************************************************************/
// THIS IS SAMPLE CODE THAT YOU CAN CHANGE AS NEEDED

import { useRef, useEffect } from 'react';

interface AppProps {
  studentCode: string;
}

export default function App({ studentCode }: AppProps) {
  // CONSTANTS
  const CANVAS_WIDTH = 200;
  const CANVAS_HEIGHT = 200;
  const CELL_WIDTH = 200 / 10;
  const CELL_HEIGHT = 200 / 10;

  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  const clearCanvas = (context?: CanvasRenderingContext2D | null) => {
    if (context) {
      context.clearRect(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT);
    }
  };

  const drawGrid = (context?: CanvasRenderingContext2D | null) => {
    if (!context) return;
    context.beginPath();
    for (let x = 0; x <= CANVAS_WIDTH; x += CELL_WIDTH) {
      context.moveTo(x, 0);
      context.lineTo(x, CANVAS_HEIGHT);
    }
    for (let y = 0; y <= CANVAS_HEIGHT; y += CELL_HEIGHT) {
      context.moveTo(0, y);
      context.lineTo(CANVAS_WIDTH, y);
    }
    context.strokeStyle = '#94a3b8';
    context.stroke();
  };

  const renderWorld = () => {
    const context = canvasRef.current
      ? canvasRef.current.getContext('2d')
      : undefined;

    clearCanvas(context);
    drawGrid(context);

    if (!context) {
      console.error('context is not defined');
      return;
    }
  };

  useEffect(() => {
    renderWorld();

    // Run the student's code (no-op when authoring — studentCode is "").
    if (studentCode) {
      try {
        eval(studentCode);
      } catch (error) {
        console.error('Error running student code:', error);
      }
    }
  }, [studentCode]);

  return (
    <canvas
      ref={canvasRef}
      width={CANVAS_WIDTH}
      height={CANVAS_HEIGHT}
    />
  );
}`
	},
	'/styles.css': {
		code: `body {
  margin: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: #f8fafc;
  font-family: system-ui, sans-serif;
}

canvas {
  border: 2px solid #cbd5e1;
  background: #ffffff;
  border-radius: 4px;
}`,
		hidden: true
	},
	'/package.json': {
		hidden: true,
		readOnly: true,
		code: `{
  "dependencies": {
    "react": "^18.0.0",
    "react-dom": "^18.0.0"
  },
  "main": "/index.tsx"
}`
	},
	'/index.tsx': {
		hidden: true,
		readOnly: true,
		code: `import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

import App from "./App";

const root = createRoot(document.getElementById("root")!);
root.render(
  <StrictMode>
    <App studentCode="" />
  </StrictMode>
);`
	},
	'/public/index.html': {
		hidden: true,
		readOnly: true,
		code: `<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Simulator</title>
  </head>
  <body>
    <div id="root"></div>
  </body>
</html>`
	},
	'/tsconfig.json': {
		hidden: true,
		readOnly: true,
		code: `{
    "include": [
      "./**/*"
    ],
    "compilerOptions": {
      "strict": true,
      "esModuleInterop": true,
      "lib": [ "dom", "es2015" ],
      "jsx": "react-jsx"
    }
}`
	}
};
