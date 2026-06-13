--
-- PostgreSQL database dump
--

\restrict CsqyCTQaWxpYMKdye3TrRjyoQ75iKHRfXWyqOBZkXnEVarqu2q1P0iLY282tia8

-- Dumped from database version 16.14
-- Dumped by pg_dump version 16.14

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: citext; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS citext WITH SCHEMA public;


--
-- Name: EXTENSION citext; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION citext IS 'data type for case-insensitive character strings';


--
-- Name: concept_difficulty_domain; Type: DOMAIN; Schema: public; Owner: codeassist
--

CREATE DOMAIN public.concept_difficulty_domain AS integer
	CONSTRAINT concept_difficulty_domain_check CHECK (((VALUE >= 0) AND (VALUE <= 5)));


ALTER DOMAIN public.concept_difficulty_domain OWNER TO codeassist;

--
-- Name: exercise_status; Type: TYPE; Schema: public; Owner: codeassist
--

CREATE TYPE public.exercise_status AS ENUM (
    'SUBMITTED',
    'GRADED'
);


ALTER TYPE public.exercise_status OWNER TO codeassist;

--
-- Name: permission; Type: TYPE; Schema: public; Owner: codeassist
--

CREATE TYPE public.permission AS ENUM (
    'MANAGE_USERS',
    'MANAGE_ROLES',
    'CONFIGURE_AI_TUTOR',
    'AUTHOR_COURSE',
    'AUTHOR_SIMULATOR',
    'GRADE_SUBMISSIONS',
    'TAKE_COURSE',
    'SUBMIT_EXERCISE',
    'REQUEST_HINT',
    'MANAGE_COURSES'
);


ALTER TYPE public.permission OWNER TO codeassist;

--
-- Name: programming_language; Type: TYPE; Schema: public; Owner: codeassist
--

CREATE TYPE public.programming_language AS ENUM (
    'PYTHON',
    'JAVA',
    'JAVASCRIPT',
    'TYPESCRIPT'
);


ALTER TYPE public.programming_language OWNER TO codeassist;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: account; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.account (
    account_id integer NOT NULL,
    first_name character varying(50) NOT NULL,
    last_name character varying(50) NOT NULL,
    date_of_birth date NOT NULL,
    email public.citext NOT NULL,
    hashed_password character varying(255) NOT NULL,
    profile_biography character varying(255),
    created_at timestamp with time zone NOT NULL,
    institution_id integer NOT NULL,
    education_level_id integer NOT NULL,
    role_id integer NOT NULL,
    profile_picture_uri character varying(255),
    password_reset_required boolean DEFAULT false NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.account OWNER TO codeassist;

--
-- Name: account_account_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.account_account_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.account_account_id_seq OWNER TO codeassist;

--
-- Name: account_account_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.account_account_id_seq OWNED BY public.account.account_id;


--
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.alembic_version (
    version_num character varying(32) NOT NULL
);


ALTER TABLE public.alembic_version OWNER TO codeassist;

--
-- Name: chatbot_conversation; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.chatbot_conversation (
    chatbot_conversation_id integer NOT NULL,
    student_id integer NOT NULL,
    exercise_id integer NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.chatbot_conversation OWNER TO codeassist;

--
-- Name: chatbot_conversation_chatbot_conversation_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.chatbot_conversation_chatbot_conversation_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.chatbot_conversation_chatbot_conversation_id_seq OWNER TO codeassist;

--
-- Name: chatbot_conversation_chatbot_conversation_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.chatbot_conversation_chatbot_conversation_id_seq OWNED BY public.chatbot_conversation.chatbot_conversation_id;


--
-- Name: chatbot_conversation_message; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.chatbot_conversation_message (
    chatbot_conversation_message_id integer NOT NULL,
    chatbot_conversation_id integer NOT NULL,
    role character varying(20) NOT NULL,
    content text NOT NULL,
    "position" integer NOT NULL
);


ALTER TABLE public.chatbot_conversation_message OWNER TO codeassist;

--
-- Name: chatbot_conversation_message_chatbot_conversation_message_i_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.chatbot_conversation_message_chatbot_conversation_message_i_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.chatbot_conversation_message_chatbot_conversation_message_i_seq OWNER TO codeassist;

--
-- Name: chatbot_conversation_message_chatbot_conversation_message_i_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.chatbot_conversation_message_chatbot_conversation_message_i_seq OWNED BY public.chatbot_conversation_message.chatbot_conversation_message_id;


--
-- Name: concept_feedback; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.concept_feedback (
    programming_concept_id integer NOT NULL,
    exercise_feedback_id integer NOT NULL,
    programming_concept_name character varying(30) NOT NULL,
    max_difficulty integer NOT NULL,
    difficulty public.concept_difficulty_domain NOT NULL
);


ALTER TABLE public.concept_feedback OWNER TO codeassist;

--
-- Name: course; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.course (
    course_id integer NOT NULL,
    title character varying(50) NOT NULL,
    description character varying(250) NOT NULL,
    created_at timestamp with time zone NOT NULL,
    instructor_id integer NOT NULL,
    institution_id integer,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.course OWNER TO codeassist;

--
-- Name: course_course_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.course_course_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.course_course_id_seq OWNER TO codeassist;

--
-- Name: course_course_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.course_course_id_seq OWNED BY public.course.course_id;


--
-- Name: difficulty_level; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.difficulty_level (
    difficulty_level_id integer NOT NULL,
    name public.citext NOT NULL
);


ALTER TABLE public.difficulty_level OWNER TO codeassist;

--
-- Name: difficulty_level_difficulty_level_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.difficulty_level_difficulty_level_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.difficulty_level_difficulty_level_id_seq OWNER TO codeassist;

--
-- Name: difficulty_level_difficulty_level_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.difficulty_level_difficulty_level_id_seq OWNED BY public.difficulty_level.difficulty_level_id;


--
-- Name: education_level; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.education_level (
    education_level_id integer NOT NULL,
    institution_id integer NOT NULL,
    name public.citext NOT NULL
);


ALTER TABLE public.education_level OWNER TO codeassist;

--
-- Name: education_level_education_level_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.education_level_education_level_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.education_level_education_level_id_seq OWNER TO codeassist;

--
-- Name: education_level_education_level_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.education_level_education_level_id_seq OWNED BY public.education_level.education_level_id;


--
-- Name: exercise; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.exercise (
    exercise_id integer NOT NULL,
    course_id integer NOT NULL,
    title character varying(30) NOT NULL,
    exercise_given text NOT NULL,
    starter_code jsonb,
    unit_tests text NOT NULL,
    proposed_solution text NOT NULL,
    created_at timestamp with time zone NOT NULL,
    deadline timestamp with time zone,
    difficulty_level_id integer NOT NULL,
    max_grade numeric(6,2) NOT NULL,
    simulator_id integer,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    programming_language public.programming_language DEFAULT 'PYTHON'::public.programming_language NOT NULL
);


ALTER TABLE public.exercise OWNER TO codeassist;

--
-- Name: exercise_concept; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.exercise_concept (
    exercise_id integer NOT NULL,
    programming_concept_id integer NOT NULL
);


ALTER TABLE public.exercise_concept OWNER TO codeassist;

--
-- Name: exercise_exercise_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.exercise_exercise_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.exercise_exercise_id_seq OWNER TO codeassist;

--
-- Name: exercise_exercise_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.exercise_exercise_id_seq OWNED BY public.exercise.exercise_id;


--
-- Name: exercise_feedback; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.exercise_feedback (
    exercise_feedback_id integer NOT NULL,
    exercise_id integer NOT NULL,
    feedback_comment character varying(255),
    student_id integer NOT NULL
);


ALTER TABLE public.exercise_feedback OWNER TO codeassist;

--
-- Name: exercise_feedback_exercise_feedback_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.exercise_feedback_exercise_feedback_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.exercise_feedback_exercise_feedback_id_seq OWNER TO codeassist;

--
-- Name: exercise_feedback_exercise_feedback_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.exercise_feedback_exercise_feedback_id_seq OWNED BY public.exercise_feedback.exercise_feedback_id;


--
-- Name: exercise_prerequisite_exercise; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.exercise_prerequisite_exercise (
    exercise_id integer NOT NULL,
    prerequisite_exercise_id integer NOT NULL
);


ALTER TABLE public.exercise_prerequisite_exercise OWNER TO codeassist;

--
-- Name: exercise_solution; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.exercise_solution (
    exercise_solution_id integer NOT NULL,
    student_id integer NOT NULL,
    exercise_id integer NOT NULL,
    student_name character varying(100) NOT NULL,
    submitted_on timestamp with time zone NOT NULL,
    solution_content text NOT NULL,
    max_grade numeric(6,2),
    current_grade numeric(6,2),
    instructor_comments text,
    exercise_status public.exercise_status NOT NULL,
    attempt_number integer NOT NULL
);


ALTER TABLE public.exercise_solution OWNER TO codeassist;

--
-- Name: exercise_solution_exercise_solution_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.exercise_solution_exercise_solution_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.exercise_solution_exercise_solution_id_seq OWNER TO codeassist;

--
-- Name: exercise_solution_exercise_solution_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.exercise_solution_exercise_solution_id_seq OWNED BY public.exercise_solution.exercise_solution_id;


--
-- Name: forgot_password_request; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.forgot_password_request (
    request_id character(64) NOT NULL,
    requested_at timestamp with time zone NOT NULL,
    account_id integer NOT NULL
);


ALTER TABLE public.forgot_password_request OWNER TO codeassist;

--
-- Name: institution; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.institution (
    institution_id integer NOT NULL,
    name public.citext NOT NULL
);


ALTER TABLE public.institution OWNER TO codeassist;

--
-- Name: institution_ai_config; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.institution_ai_config (
    institution_ai_config_id integer NOT NULL,
    institution_id integer NOT NULL,
    provider character varying NOT NULL,
    model character varying NOT NULL,
    api_key_encrypted text NOT NULL
);


ALTER TABLE public.institution_ai_config OWNER TO codeassist;

--
-- Name: institution_ai_config_institution_ai_config_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.institution_ai_config_institution_ai_config_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.institution_ai_config_institution_ai_config_id_seq OWNER TO codeassist;

--
-- Name: institution_ai_config_institution_ai_config_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.institution_ai_config_institution_ai_config_id_seq OWNED BY public.institution_ai_config.institution_ai_config_id;


--
-- Name: institution_institution_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.institution_institution_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.institution_institution_id_seq OWNER TO codeassist;

--
-- Name: institution_institution_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.institution_institution_id_seq OWNED BY public.institution.institution_id;


--
-- Name: lecture; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.lecture (
    lecture_id integer NOT NULL,
    name character varying(30) NOT NULL,
    lecture_slides_uri character varying(255) NOT NULL,
    course_id integer NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.lecture OWNER TO codeassist;

--
-- Name: lecture_lecture_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.lecture_lecture_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.lecture_lecture_id_seq OWNER TO codeassist;

--
-- Name: lecture_lecture_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.lecture_lecture_id_seq OWNED BY public.lecture.lecture_id;


--
-- Name: lecture_prerequisite_exercise; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.lecture_prerequisite_exercise (
    exercise_id integer NOT NULL,
    prerequisite_lecture_id integer NOT NULL
);


ALTER TABLE public.lecture_prerequisite_exercise OWNER TO codeassist;

--
-- Name: programming_concept; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.programming_concept (
    programming_concept_id integer NOT NULL,
    name public.citext NOT NULL,
    institution_id integer
);


ALTER TABLE public.programming_concept OWNER TO codeassist;

--
-- Name: programming_concept_programming_concept_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.programming_concept_programming_concept_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.programming_concept_programming_concept_id_seq OWNER TO codeassist;

--
-- Name: programming_concept_programming_concept_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.programming_concept_programming_concept_id_seq OWNED BY public.programming_concept.programming_concept_id;


--
-- Name: role; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.role (
    role_id integer NOT NULL,
    institution_id integer NOT NULL,
    name public.citext NOT NULL
);


ALTER TABLE public.role OWNER TO codeassist;

--
-- Name: role_permission; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.role_permission (
    role_id integer NOT NULL,
    permission public.permission NOT NULL
);


ALTER TABLE public.role_permission OWNER TO codeassist;

--
-- Name: role_role_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.role_role_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.role_role_id_seq OWNER TO codeassist;

--
-- Name: role_role_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.role_role_id_seq OWNED BY public.role.role_id;


--
-- Name: simulator; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.simulator (
    simulator_id integer NOT NULL,
    institution_id integer NOT NULL,
    name character varying(50) NOT NULL,
    app_code text NOT NULL
);


ALTER TABLE public.simulator OWNER TO codeassist;

--
-- Name: simulator_simulator_id_seq; Type: SEQUENCE; Schema: public; Owner: codeassist
--

CREATE SEQUENCE public.simulator_simulator_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.simulator_simulator_id_seq OWNER TO codeassist;

--
-- Name: simulator_simulator_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: codeassist
--

ALTER SEQUENCE public.simulator_simulator_id_seq OWNED BY public.simulator.simulator_id;


--
-- Name: student_course; Type: TABLE; Schema: public; Owner: codeassist
--

CREATE TABLE public.student_course (
    student_id integer NOT NULL,
    course_id integer NOT NULL
);


ALTER TABLE public.student_course OWNER TO codeassist;

--
-- Name: account account_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.account ALTER COLUMN account_id SET DEFAULT nextval('public.account_account_id_seq'::regclass);


--
-- Name: chatbot_conversation chatbot_conversation_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.chatbot_conversation ALTER COLUMN chatbot_conversation_id SET DEFAULT nextval('public.chatbot_conversation_chatbot_conversation_id_seq'::regclass);


--
-- Name: chatbot_conversation_message chatbot_conversation_message_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.chatbot_conversation_message ALTER COLUMN chatbot_conversation_message_id SET DEFAULT nextval('public.chatbot_conversation_message_chatbot_conversation_message_i_seq'::regclass);


--
-- Name: course course_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.course ALTER COLUMN course_id SET DEFAULT nextval('public.course_course_id_seq'::regclass);


--
-- Name: difficulty_level difficulty_level_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.difficulty_level ALTER COLUMN difficulty_level_id SET DEFAULT nextval('public.difficulty_level_difficulty_level_id_seq'::regclass);


--
-- Name: education_level education_level_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.education_level ALTER COLUMN education_level_id SET DEFAULT nextval('public.education_level_education_level_id_seq'::regclass);


--
-- Name: exercise exercise_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise ALTER COLUMN exercise_id SET DEFAULT nextval('public.exercise_exercise_id_seq'::regclass);


--
-- Name: exercise_feedback exercise_feedback_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_feedback ALTER COLUMN exercise_feedback_id SET DEFAULT nextval('public.exercise_feedback_exercise_feedback_id_seq'::regclass);


--
-- Name: exercise_solution exercise_solution_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_solution ALTER COLUMN exercise_solution_id SET DEFAULT nextval('public.exercise_solution_exercise_solution_id_seq'::regclass);


--
-- Name: institution institution_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.institution ALTER COLUMN institution_id SET DEFAULT nextval('public.institution_institution_id_seq'::regclass);


--
-- Name: institution_ai_config institution_ai_config_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.institution_ai_config ALTER COLUMN institution_ai_config_id SET DEFAULT nextval('public.institution_ai_config_institution_ai_config_id_seq'::regclass);


--
-- Name: lecture lecture_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.lecture ALTER COLUMN lecture_id SET DEFAULT nextval('public.lecture_lecture_id_seq'::regclass);


--
-- Name: programming_concept programming_concept_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.programming_concept ALTER COLUMN programming_concept_id SET DEFAULT nextval('public.programming_concept_programming_concept_id_seq'::regclass);


--
-- Name: role role_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.role ALTER COLUMN role_id SET DEFAULT nextval('public.role_role_id_seq'::regclass);


--
-- Name: simulator simulator_id; Type: DEFAULT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.simulator ALTER COLUMN simulator_id SET DEFAULT nextval('public.simulator_simulator_id_seq'::regclass);


--
-- Name: account account_email_key; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.account
    ADD CONSTRAINT account_email_key UNIQUE (email);


--
-- Name: account account_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.account
    ADD CONSTRAINT account_pkey PRIMARY KEY (account_id);


--
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- Name: chatbot_conversation_message chatbot_conversation_message_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.chatbot_conversation_message
    ADD CONSTRAINT chatbot_conversation_message_pkey PRIMARY KEY (chatbot_conversation_message_id);


--
-- Name: chatbot_conversation chatbot_conversation_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.chatbot_conversation
    ADD CONSTRAINT chatbot_conversation_pkey PRIMARY KEY (chatbot_conversation_id);


--
-- Name: concept_feedback concept_feedback_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.concept_feedback
    ADD CONSTRAINT concept_feedback_pkey PRIMARY KEY (programming_concept_id, exercise_feedback_id);


--
-- Name: course course_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.course
    ADD CONSTRAINT course_pkey PRIMARY KEY (course_id);


--
-- Name: difficulty_level difficulty_level_name_key; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.difficulty_level
    ADD CONSTRAINT difficulty_level_name_key UNIQUE (name);


--
-- Name: difficulty_level difficulty_level_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.difficulty_level
    ADD CONSTRAINT difficulty_level_pkey PRIMARY KEY (difficulty_level_id);


--
-- Name: education_level education_level_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.education_level
    ADD CONSTRAINT education_level_pkey PRIMARY KEY (education_level_id);


--
-- Name: exercise_concept exercise_concept_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_concept
    ADD CONSTRAINT exercise_concept_pkey PRIMARY KEY (exercise_id, programming_concept_id);


--
-- Name: exercise_feedback exercise_feedback_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_feedback
    ADD CONSTRAINT exercise_feedback_pkey PRIMARY KEY (exercise_feedback_id);


--
-- Name: exercise exercise_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise
    ADD CONSTRAINT exercise_pkey PRIMARY KEY (exercise_id);


--
-- Name: exercise_prerequisite_exercise exercise_prerequisite_exercise_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_prerequisite_exercise
    ADD CONSTRAINT exercise_prerequisite_exercise_pkey PRIMARY KEY (exercise_id, prerequisite_exercise_id);


--
-- Name: exercise_solution exercise_solution_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_solution
    ADD CONSTRAINT exercise_solution_pkey PRIMARY KEY (exercise_solution_id);


--
-- Name: forgot_password_request forgot_password_request_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.forgot_password_request
    ADD CONSTRAINT forgot_password_request_pkey PRIMARY KEY (request_id);


--
-- Name: institution_ai_config institution_ai_config_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.institution_ai_config
    ADD CONSTRAINT institution_ai_config_pkey PRIMARY KEY (institution_ai_config_id);


--
-- Name: institution institution_name_key; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.institution
    ADD CONSTRAINT institution_name_key UNIQUE (name);


--
-- Name: institution institution_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.institution
    ADD CONSTRAINT institution_pkey PRIMARY KEY (institution_id);


--
-- Name: lecture lecture_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.lecture
    ADD CONSTRAINT lecture_pkey PRIMARY KEY (lecture_id);


--
-- Name: lecture_prerequisite_exercise lecture_prerequisite_exercise_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.lecture_prerequisite_exercise
    ADD CONSTRAINT lecture_prerequisite_exercise_pkey PRIMARY KEY (exercise_id, prerequisite_lecture_id);


--
-- Name: programming_concept programming_concept_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.programming_concept
    ADD CONSTRAINT programming_concept_pkey PRIMARY KEY (programming_concept_id);


--
-- Name: role_permission role_permission_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.role_permission
    ADD CONSTRAINT role_permission_pkey PRIMARY KEY (role_id, permission);


--
-- Name: role role_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.role
    ADD CONSTRAINT role_pkey PRIMARY KEY (role_id);


--
-- Name: simulator simulator_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.simulator
    ADD CONSTRAINT simulator_pkey PRIMARY KEY (simulator_id);


--
-- Name: student_course student_course_pkey; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.student_course
    ADD CONSTRAINT student_course_pkey PRIMARY KEY (student_id, course_id);


--
-- Name: institution_ai_config unique_ai_config_per_institution; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.institution_ai_config
    ADD CONSTRAINT unique_ai_config_per_institution UNIQUE (institution_id);


--
-- Name: exercise_solution unique_attempt_per_student_per_exercise; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_solution
    ADD CONSTRAINT unique_attempt_per_student_per_exercise UNIQUE (student_id, exercise_id, attempt_number);


--
-- Name: education_level unique_education_level_per_institution; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.education_level
    ADD CONSTRAINT unique_education_level_per_institution UNIQUE (institution_id, name);


--
-- Name: chatbot_conversation_message unique_message_position_per_conversation; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.chatbot_conversation_message
    ADD CONSTRAINT unique_message_position_per_conversation UNIQUE (chatbot_conversation_id, "position");


--
-- Name: programming_concept unique_name_institutionId; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.programming_concept
    ADD CONSTRAINT "unique_name_institutionId" UNIQUE (name, institution_id);


--
-- Name: role unique_role_per_institution; Type: CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.role
    ADD CONSTRAINT unique_role_per_institution UNIQUE (institution_id, name);


--
-- Name: ix_exercise_solution_latest_attempt; Type: INDEX; Schema: public; Owner: codeassist
--

CREATE INDEX ix_exercise_solution_latest_attempt ON public.exercise_solution USING btree (student_id, exercise_id, submitted_on);


--
-- Name: account account_education_level_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.account
    ADD CONSTRAINT account_education_level_id_fkey FOREIGN KEY (education_level_id) REFERENCES public.education_level(education_level_id);


--
-- Name: account account_institution_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.account
    ADD CONSTRAINT account_institution_id_fkey FOREIGN KEY (institution_id) REFERENCES public.institution(institution_id);


--
-- Name: account account_role_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.account
    ADD CONSTRAINT account_role_id_fkey FOREIGN KEY (role_id) REFERENCES public.role(role_id);


--
-- Name: chatbot_conversation chatbot_conversation_exercise_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.chatbot_conversation
    ADD CONSTRAINT chatbot_conversation_exercise_id_fkey FOREIGN KEY (exercise_id) REFERENCES public.exercise(exercise_id);


--
-- Name: chatbot_conversation_message chatbot_conversation_message_chatbot_conversation_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.chatbot_conversation_message
    ADD CONSTRAINT chatbot_conversation_message_chatbot_conversation_id_fkey FOREIGN KEY (chatbot_conversation_id) REFERENCES public.chatbot_conversation(chatbot_conversation_id);


--
-- Name: chatbot_conversation chatbot_conversation_student_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.chatbot_conversation
    ADD CONSTRAINT chatbot_conversation_student_id_fkey FOREIGN KEY (student_id) REFERENCES public.account(account_id);


--
-- Name: concept_feedback concept_feedback_exercise_feedback_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.concept_feedback
    ADD CONSTRAINT concept_feedback_exercise_feedback_id_fkey FOREIGN KEY (exercise_feedback_id) REFERENCES public.exercise_feedback(exercise_feedback_id);


--
-- Name: concept_feedback concept_feedback_programming_concept_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.concept_feedback
    ADD CONSTRAINT concept_feedback_programming_concept_id_fkey FOREIGN KEY (programming_concept_id) REFERENCES public.programming_concept(programming_concept_id);


--
-- Name: course course_institution_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.course
    ADD CONSTRAINT course_institution_id_fkey FOREIGN KEY (institution_id) REFERENCES public.institution(institution_id);


--
-- Name: course course_instructor_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.course
    ADD CONSTRAINT course_instructor_id_fkey FOREIGN KEY (instructor_id) REFERENCES public.account(account_id);


--
-- Name: education_level education_level_institution_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.education_level
    ADD CONSTRAINT education_level_institution_id_fkey FOREIGN KEY (institution_id) REFERENCES public.institution(institution_id);


--
-- Name: exercise_concept exercise_concept_exercise_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_concept
    ADD CONSTRAINT exercise_concept_exercise_id_fkey FOREIGN KEY (exercise_id) REFERENCES public.exercise(exercise_id);


--
-- Name: exercise_concept exercise_concept_programming_concept_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_concept
    ADD CONSTRAINT exercise_concept_programming_concept_id_fkey FOREIGN KEY (programming_concept_id) REFERENCES public.programming_concept(programming_concept_id);


--
-- Name: exercise exercise_course_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise
    ADD CONSTRAINT exercise_course_id_fkey FOREIGN KEY (course_id) REFERENCES public.course(course_id);


--
-- Name: exercise exercise_difficulty_level_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise
    ADD CONSTRAINT exercise_difficulty_level_id_fkey FOREIGN KEY (difficulty_level_id) REFERENCES public.difficulty_level(difficulty_level_id);


--
-- Name: exercise_feedback exercise_feedback_exercise_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_feedback
    ADD CONSTRAINT exercise_feedback_exercise_id_fkey FOREIGN KEY (exercise_id) REFERENCES public.exercise(exercise_id);


--
-- Name: exercise_feedback exercise_feedback_student_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_feedback
    ADD CONSTRAINT exercise_feedback_student_id_fkey FOREIGN KEY (student_id) REFERENCES public.account(account_id);


--
-- Name: exercise_prerequisite_exercise exercise_prerequisite_exercise_exercise_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_prerequisite_exercise
    ADD CONSTRAINT exercise_prerequisite_exercise_exercise_id_fkey FOREIGN KEY (exercise_id) REFERENCES public.exercise(exercise_id);


--
-- Name: exercise_prerequisite_exercise exercise_prerequisite_exercise_prerequisite_exercise_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_prerequisite_exercise
    ADD CONSTRAINT exercise_prerequisite_exercise_prerequisite_exercise_id_fkey FOREIGN KEY (prerequisite_exercise_id) REFERENCES public.exercise(exercise_id);


--
-- Name: exercise exercise_simulator_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise
    ADD CONSTRAINT exercise_simulator_id_fkey FOREIGN KEY (simulator_id) REFERENCES public.simulator(simulator_id);


--
-- Name: exercise_solution exercise_solution_exercise_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_solution
    ADD CONSTRAINT exercise_solution_exercise_id_fkey FOREIGN KEY (exercise_id) REFERENCES public.exercise(exercise_id);


--
-- Name: exercise_solution exercise_solution_student_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.exercise_solution
    ADD CONSTRAINT exercise_solution_student_id_fkey FOREIGN KEY (student_id) REFERENCES public.account(account_id);


--
-- Name: forgot_password_request forgot_password_request_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.forgot_password_request
    ADD CONSTRAINT forgot_password_request_account_id_fkey FOREIGN KEY (account_id) REFERENCES public.account(account_id);


--
-- Name: institution_ai_config institution_ai_config_institution_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.institution_ai_config
    ADD CONSTRAINT institution_ai_config_institution_id_fkey FOREIGN KEY (institution_id) REFERENCES public.institution(institution_id);


--
-- Name: lecture lecture_course_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.lecture
    ADD CONSTRAINT lecture_course_id_fkey FOREIGN KEY (course_id) REFERENCES public.course(course_id);


--
-- Name: lecture_prerequisite_exercise lecture_prerequisite_exercise_exercise_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.lecture_prerequisite_exercise
    ADD CONSTRAINT lecture_prerequisite_exercise_exercise_id_fkey FOREIGN KEY (exercise_id) REFERENCES public.exercise(exercise_id);


--
-- Name: lecture_prerequisite_exercise lecture_prerequisite_exercise_prerequisite_lecture_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.lecture_prerequisite_exercise
    ADD CONSTRAINT lecture_prerequisite_exercise_prerequisite_lecture_id_fkey FOREIGN KEY (prerequisite_lecture_id) REFERENCES public.lecture(lecture_id);


--
-- Name: programming_concept programming_concept_institution_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.programming_concept
    ADD CONSTRAINT programming_concept_institution_id_fkey FOREIGN KEY (institution_id) REFERENCES public.institution(institution_id);


--
-- Name: role role_institution_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.role
    ADD CONSTRAINT role_institution_id_fkey FOREIGN KEY (institution_id) REFERENCES public.institution(institution_id);


--
-- Name: role_permission role_permission_role_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.role_permission
    ADD CONSTRAINT role_permission_role_id_fkey FOREIGN KEY (role_id) REFERENCES public.role(role_id);


--
-- Name: simulator simulator_institution_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.simulator
    ADD CONSTRAINT simulator_institution_id_fkey FOREIGN KEY (institution_id) REFERENCES public.institution(institution_id);


--
-- Name: student_course student_course_course_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.student_course
    ADD CONSTRAINT student_course_course_id_fkey FOREIGN KEY (course_id) REFERENCES public.course(course_id);


--
-- Name: student_course student_course_student_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: codeassist
--

ALTER TABLE ONLY public.student_course
    ADD CONSTRAINT student_course_student_id_fkey FOREIGN KEY (student_id) REFERENCES public.account(account_id);


--
-- PostgreSQL database dump complete
--

\unrestrict CsqyCTQaWxpYMKdye3TrRjyoQ75iKHRfXWyqOBZkXnEVarqu2q1P0iLY282tia8

