# CodeAssist: AI-Enabled Programming Tutor

> **This project was presented as my final year senior project towards my Computer Science degree.**

CodeAssist is an educational platform that focuses on helping novice programmers learn programming concepts effectively using personalized and instant feedback during exercises by leveraging AI and LLM models to provide next-step hints on the exercise and small a simulator/animation controlled by the student's code.

## Watch a Video Demo

You can find a video demo of CodeAssist on YouTube [here](https://www.youtube.com/watch?v=tfeOYUQJqlI).

## Software Design

This project follows the Clean Architecture which is described in Robert Martin's book of the same title.

Clean Architecture aims to keep implementation details like storage and services out of the way of the core domain entities and logic.

This approach draws boundaries between different layers with the inner-most layer being pure domain entities followed by the application layer where the domain application logic lives and is enforced, finally higher level layers that include adapters bridging between the inner layers and the outer implementation detail layers including storage (database, memory, etc...) and services (code runner).

The goal is to make domain entities and logic have minimal reasons to change. If we need to change the database used, the code runner used, or any other technology that is not related to the domain or the core of the software which are the domain entities and the use cases should not have to change. Additionally, this approach makes teseting simpler by allowing for swapping Mocks in place of the real implementation.

To achieve this decoupling and separation of concerns, we should follow the dependency rule and never break it in the project. The dependency rule states that only outer layers (most likely to change) are allowed to depend on inner layers (least likely to change). The dependency direction points from the outside inward.

![Clean Architecture Diagram](Diagrams/CleanArchitectureDiagram.jpg)

### Domain Class Diagram

![Domain Class Diagram](Diagrams/Domain_Class_Diagram.png)

### Database Diagram

![Database Diagram](Diagrams/Database_Diagram.png)

## AI Guardrails

- **Next-step hints:** To make this project effective at teaching students programming concepts the assistant should not give full code solutions for exercises but instead limit their response to next-step hints based on the exercise's context, the programming concepts covered in that exercise (specified by the instructor), and the current student's code
- **Refusing to respond to questions out of topic:** The assistant should refuse to answer any questions that are not related to the exercise or to programming in general. Example: asking "Who won the Champion's League final last night" would be rejected.

## Code Execution and Simulators

### Code Execution

When creating an exercise, the instructor will need to fill in the following fields:

- **Starter code:** Exercise setup code with a `Solution` class where the student's code will eventually be written by the student
- **Editable lines:** The instructor specifies which lines the student is allowed to modify on their code editor when solving the exercise
- **Unit tests:** These tests will be added to the student's code when the code is run to make sure that the student's code is correct
- **Propsed solution:** Instructor-provided solution to the exercise that the student can check after they have submitted their solution for an exercise

### Simulators

Instructors create simulators which can later be chosen during the exercise creation process. Simulators are a small animation that matches the theme and context of the exercise that help the student understand their code by visualizing it and bringing it to life.

It is important that these animations run even if the student's code contains logic errors, this helps students see where they went wrong.

Instructors have access to an AI assistant in the simulator creation page that can help them put their vision into code.

The ideal case is for the instructor to parse the standard output (`stdout`) from the student's code as JSON and use the parsed fields to control the simulator. The JSON string output from the student running their code will be automatically passed to the simulator.

The platform uses `sandpack-react` for building and rendering simulator animations. Simulators are built in `React` with `TypeScript` so the instructor will have to write `tsx` code to build a simulator.

> Sometimes the simulator does not run only the FIRST time that the "Run" button is clicked. This is a known issue that will be fixed.

## Solving an Exercise

When students visit an exercise's page they are provided with a code editor that contains the instructor's "Starter code", an AI chat panel to access the assistant, and the starting state of the simulator rendered on the screen.

When the student finishes solving the exercise, they can submit their solution to be reviewed by the instructor. When submitting a solution to an exercise, the student is shown a popup that asks for their feedback on the difficulty they had with each programming concept that was covered in that exercise.

Once their solution has been reviewed and graded by the instructor, they can review their grade, check any comments left by the instructor, and get access to the "Show Proposed Solution" button to check what the instructor's solution looks like.

## Grading an Exercise

Instructors can grade the students' submitted solutions by reviewing the code, running it, and seeing how it control the simulator. They can leave comments for the student to be reviewed later and finally add their grade.

The instructor also has access to a small summary of all the feedback submitted by students on each of the programming concept's difficulty for that exercise.

## Technology Stack

### Backend Application

- **Python and FastAPI**: `Python` backend application with a REST API built with `FastAPI`
- **PostgreSQL and SQLAlchemy:** `PostgreSQL` data persistence for the application data accessed through `SQLAlchemy`
- **Redis:** `Redis` for session management and persistence

### Frontend Application

- **Next.js and TailwindCSS:** Frontend application built with `Next.js` and using `TailwindCSS`
- **Sandpack:** `Sandpack` used for simulator rendering

### Code Runner

Custom-built service that runs the code provided in a sandboxed environment with guardrails against infinite loops, memory exploitation, fork-bombing, etc...

The service returns the status of the unit tests, how long the code ran for, any errors it might've thrown, and the standard output generated by the code.

### AI Provider

When an institution admin sets up the AI config for their institution, AI-enabled features are unlocked and can be used through the institution's AI provider API key.
