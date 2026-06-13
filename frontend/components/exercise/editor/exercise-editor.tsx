'use client';

import { Suspense, useRef } from 'react';

import {
	Select,
	SelectContent,
	SelectGroup,
	SelectItem,
	SelectLabel,
	SelectTrigger,
	SelectValue
} from '@/components/ui/select';
import { Input } from '@/components/ui/input';
import { Slider } from '@/components/ui/slider';

import ExerciseEditorActionBar from './exercise-editor-action-bar';
import AdminCodeEditor from '@/components/code-editor/admin-code-editor';
import ProgrammingConceptInput from './programming-concept-input';

import { editor } from 'monaco-editor';

import type {
	DifficultyLevelType,
	ExerciseType,
	LectureType,
	SimulatorType
} from '@/lib/types/entity-types';
import type * as Monaco from 'monaco-editor/esm/vs/editor/editor.api';
import Tiptap from '@/components/tip-tap-editor/tip-tap-editor';
import { useExerciseEditorStore } from '@/components/providers/exercise-editor-provider';
import LecturePrerequisitePopover from './lecture-prerequisite-popover';
import ExercisePrerequisitePopover from './exercise-prerequisite-popover';
import moment from 'moment-timezone';
import dynamic from 'next/dynamic';
import ProgrammingLanguageSelect from './programming-language-select';

interface ExerciseEditorProps {
	exercise?: ExerciseType;
	simulators?: SimulatorType[];
	courseURI: string;
	difficultyLevels: DifficultyLevelType[];
	courseLectures: LectureType[];
	courseExercises: ExerciseType[];
}

const ExerciseEditor = ({
	exercise,
	courseLectures,
	courseExercises,
	simulators,
	courseURI,
	difficultyLevels
}: ExerciseEditorProps) => {
	const {
		title,
		deadline,
		difficultyLevel,
		simulator,
		exerciseGiven,
		starterCode,
		unitTests,
		proposedSolution,
		setTitle,
		setProposedSolution,
		setUnitTests,
		setCode,
		setEditableLines,
		setExerciseGiven,
		setDeadline,
		setDifficultyLevel,
		setSimulator
	} = useExerciseEditorStore(state => state);

	const starterCodeAdminEditorRef =
		useRef<editor.IStandaloneCodeEditor | null>(null);

	function handleStarterCodeAdminEditorDidMount(
		editor: editor.IStandaloneCodeEditor,
		monaco: typeof Monaco
	) {
		starterCodeAdminEditorRef.current = editor;
	}

	return (
		<>
			<div className="flex w-[1000px] flex-col items-start gap-20">
				<div className="grid w-full grid-cols-2 gap-10">
					<div className="flex w-full flex-col items-start gap-2">
						<label className="text-xl font-semibold text-foreground">
							Exercise Title{' '}
							<span className="text-red-600">*</span>
						</label>
						<Input
							className="bg-white text-base font-semibold text-foreground"
							type="text"
							name="title"
							defaultValue={title}
							required
							onChange={e => setTitle(e.target.value)}
							placeholder="Title"
							form="saveExerciseForm"
						/>
					</div>

					<div className="flex w-full flex-col items-start gap-2">
						<label className="text-xl font-semibold text-foreground">
							Maximum Grade{' '}
							<span className="text-red-600">*</span>
						</label>
						<Input
							className="bg-white text-base font-semibold text-foreground"
							type="number"
							name="maxGrade"
							defaultValue={exercise?.maxGrade}
							required
							placeholder="100"
							form="saveExerciseForm"
						/>
					</div>
					<div className="flex w-full flex-col items-start gap-2">
						<label className="text-xl font-semibold text-foreground">
							Difficulty Level
						</label>
						<div className="flex w-full items-center justify-between">
							<label>Easy</label>
							<label>Intermediate</label>
							<label>Hard</label>
						</div>
						<Slider
							min={1}
							name="difficultyLevel"
							value={[difficultyLevel.difficultyLevelId]}
							max={3}
							step={1}
							onValueChange={value => {
								const difficultyLevelId = value[0];
								setDifficultyLevel({
									difficultyLevelId: difficultyLevelId,
									name: difficultyLevels[
										difficultyLevelId - 1
									].name
								});
							}}
						/>
					</div>

					<div className="flex w-full flex-col items-start gap-2">
						<div className="flex flex-col">
							<label className="text-xl font-semibold text-foreground">
								Deadline
							</label>
						</div>
						<div className="flex w-full items-center gap-4">
							<DesktopDateTimePicker
								className="w-full"
								timezone="default"
								closeOnSelect={false}
								minDateTime={moment()}
								value={deadline ? moment(deadline) : undefined}
								onChange={newValue =>
									setDeadline(newValue?.format()!)
								}
							/>
						</div>
					</div>

					<div className="flex w-full flex-col items-start gap-2">
						<label className="text-xl font-semibold text-foreground">
							Simulator
						</label>
						<Select
							required
							name="simulator"
							onValueChange={value =>
								setSimulator(
									simulators?.find(
										simulator =>
											simulator.name.toUpperCase() ===
											value.toUpperCase()
									)
								)
							}
							value={simulator?.name ?? 'No Simulator'}
						>
							<SelectTrigger className="h-10 bg-white text-base font-semibold">
								<SelectValue
									className="bg-white text-base font-semibold"
									placeholder="Choose a Simulator"
								/>
							</SelectTrigger>
							<SelectContent className="border-none text-base font-semibold">
								<SelectGroup className="border-none bg-white py-2">
									<SelectLabel>Simulators</SelectLabel>
									{simulators?.map(simulator => (
										<SelectItem
											className="text-base font-semibold hover:bg-accent"
											value={simulator.name}
											key={simulator.name}
										>
											{simulator.name}
										</SelectItem>
									))}
								</SelectGroup>
							</SelectContent>
						</Select>
					</div>

					<div className="flex w-full flex-col items-start gap-2">
						<label className="text-xl font-semibold text-foreground">
							Programming Concepts{' '}
							<span className="text-red-600">*</span>
						</label>
						<ProgrammingConceptInput />
					</div>
					<div className="flex flex-col items-start gap-2">
						<label className="text-xl font-semibold text-foreground">
							Lectures Pre-requisites
						</label>
						<LecturePrerequisitePopover
							courseLectures={courseLectures}
						/>
					</div>

					<div className="flex flex-col items-start gap-2">
						<label className="text-xl font-semibold text-foreground">
							Exercises Pre-requisites
						</label>
						<ExercisePrerequisitePopover
							courseExercises={courseExercises}
						/>
					</div>
				</div>

				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-2xl font-semibold text-foreground">
						Exercise Given <span className="text-red-600">*</span>
					</label>
					<Suspense fallback={'Loading...'}>
						<Tiptap
							onChange={content =>
								setExerciseGiven(JSON.stringify(content))
							}
							placeholder="Write the exercise given here..."
							content={exerciseGiven}
						/>
					</Suspense>
				</div>

				<div className="flex w-full flex-col gap-4">
					<div className="flex flex-col items-start gap-6">
						<div className="flex flex-col">
							<label className="text-3xl font-semibold text-foreground">
								Starter Code
							</label>
							<p>
								Write code for students to start with. You can
								instantiate the &apos;Solution&apos; class in
								your unit tests
							</p>
						</div>

						<ProgrammingLanguageSelect />

						<AdminCodeEditor
							code={starterCode?.code}
							setModifiedCode={content => setCode(content)}
							onMount={handleStarterCodeAdminEditorDidMount}
						/>
					</div>

					<div className="flex flex-col items-start gap-2">
						<div className="flex flex-col">
							<label className="text-xl font-semibold text-foreground">
								Editable Lines
							</label>
							<p>
								Lines that the students are allowed to edit.
								Line numbers should be comma separated (e.g.
								1,2,3,4,...)
							</p>
						</div>
						<Input
							name="editableLines"
							className="bg-white text-base font-semibold text-foreground"
							type="text"
							value={starterCode?.editableLines ?? ''}
							onChange={event =>
								setEditableLines(event.target.value)
							}
							placeholder="1,2,3,4,..."
						/>
					</div>
				</div>

				<div className="flex flex-col items-start gap-6">
					<div className="flex flex-col">
						<label className="text-3xl font-semibold text-foreground">
							Unit Tests <span className="text-red-600">*</span>
						</label>
						<p>
							Validate student code using Python&apos;s{' '}
							<code className="rounded-md bg-white px-2">
								unittest
							</code>{' '}
							library
						</p>
					</div>
					<AdminCodeEditor
						code={unitTests}
						setModifiedCode={content => setUnitTests(content)}
					/>
				</div>

				<div className="flex flex-col items-start gap-6">
					<div>
						<label className="text-3xl font-semibold text-foreground">
							Proposed Solution
						</label>
						<p>
							This solution will only be visible to the students
							after their solution has been graded
						</p>
					</div>
					<AdminCodeEditor
						code={proposedSolution}
						setModifiedCode={content =>
							setProposedSolution(content)
						}
					/>
				</div>
			</div>
			<ExerciseEditorActionBar
				starterCodeLineCount={starterCodeAdminEditorRef.current
					?.getModel()
					?.getLineCount()}
				courseURI={courseURI}
				exerciseId={exercise?.exerciseId}
			/>
		</>
	);
};

export default ExerciseEditor;

const DesktopDateTimePicker = dynamic(
	() => import('@mui/x-date-pickers').then(mod => mod.DesktopDateTimePicker),
	{ ssr: false }
);
