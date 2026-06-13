import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';

import { MemoizedReactMarkdown } from '../markdown/memoized-react-markdown';
import { CodeBlock } from '../ui/codeblock';
import { cn } from '@/lib/utils';

interface MarkdownFormatterProps {
	markdownText: string;
}

const MarkdownFormatter = ({ markdownText }: MarkdownFormatterProps) => {
	return (
		<MemoizedReactMarkdown
			className="prose whitespace-pre-wrap break-words dark:prose-invert prose-p:leading-relaxed prose-pre:p-0"
			remarkPlugins={[remarkGfm, remarkMath]}
			components={{
				p({ children }) {
					return (
						<p className="my-0 py-0 text-foreground">{children}</p>
					);
				},
				ul({ children }) {
					return <ul className="my-0 py-0">{children}</ul>;
				},
				li({ children }) {
					return (
						<li className="my-0 py-0 marker:text-foreground">
							{children}
						</li>
					);
				},
				code({ node, inline, className, children, ...props }) {
					if (children.length) {
						if (children[0] == '▍') {
							return (
								<span className="mt-1 animate-pulse cursor-default">
									▍
								</span>
							);
						}

						children[0] = (children[0] as string).replace(
							'`▍`',
							'▍'
						);
					}

					const match = /language-(\w+)/.exec(className || '');

					if (inline) {
						return (
							<code
								className={cn(
									'rounded-md bg-white p-1 text-foreground',
									className
								)}
								{...props}
							>
								{children}
							</code>
						);
					}

					return (
						<CodeBlock
							key={Math.random()}
							language={(match && match[1]) || ''}
							value={String(children).replace(/\n$/, '')}
							{...props}
						/>
					);
				}
			}}
		>
			{markdownText}
		</MemoizedReactMarkdown>
	);
};

export default MarkdownFormatter;
