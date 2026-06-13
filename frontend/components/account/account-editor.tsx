'use client';

import { useState } from 'react';
import { toast } from 'sonner';
import { saveAccount } from '@/app/(actions)/account-actions';
import { Input } from '../ui/input';
import EducationLevelPopover from './education-level-popover';
import RoleSelectionPopover from './role-selection-popover';
import {
	AccountType,
	EducationLevelType,
	RoleType
} from '@/lib/types/entity-types';
import Link from 'next/link';
import { Button } from '../ui/button';

interface AccountEditorProps {
	account?: AccountType;
	roles: RoleType[];
	educationLevels: EducationLevelType[];
}

const AccountEditor = ({
	account,
	roles,
	educationLevels
}: AccountEditorProps) => {
	const [educationLevel, setEducationLevel] = useState<
		EducationLevelType | undefined
	>(account?.educationLevel);

	const [role, setRole] = useState<RoleType | undefined>(account?.role);

	return (
		<form
			className="flex w-full flex-col items-start gap-2"
			id={account ? 'saveAccountForm' : 'addAccountForm'}
			action={async formData => {
				if (!educationLevel?.name) {
					toast.error('You must choose an education level');
					return;
				}

				formData.set('educationLevelName', educationLevel.name);

				if (!role?.name) {
					toast.error('You must choose a role');
					return;
				}

				formData.set('roleName', role.name);

				const result = await saveAccount(formData, account?.accountId);

				if (result?.error) {
					toast.error(result.error);
					return;
				}

				toast.success(result.message);
			}}
		>
			<div className="grid w-full grid-cols-2 gap-4">
				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						First Name <span className="text-red-600">*</span>
					</label>
					<Input
						defaultValue={account?.firstName}
						className="bg-white text-base font-semibold text-foreground"
						type="text"
						name="firstName"
						required
						placeholder="John"
					/>
				</div>

				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						Last Name <span className="text-red-600">*</span>
					</label>
					<Input
						defaultValue={account?.lastName}
						className="bg-white text-base font-semibold text-foreground"
						type="text"
						name="lastName"
						required
						placeholder="Doe"
					/>
				</div>
			</div>
			<div className="flex w-full flex-col items-start gap-2">
				<label className="text-xl font-semibold text-foreground">
					Date of birth <span className="text-red-600">*</span>
				</label>
				<Input
					defaultValue={account?.dateOfBirth}
					required
					type="date"
					name="dateOfBirth"
					className="flex flex-col items-start bg-white text-lg font-semibold text-foreground"
				/>
			</div>

			<div className="flex w-full flex-col items-start gap-2">
				<label className="text-xl font-semibold text-foreground">
					Email <span className="text-red-600">*</span>
				</label>
				<Input
					defaultValue={account?.email}
					className="bg-white text-base font-semibold text-foreground"
					type="email"
					name="email"
					required
					placeholder="john.doe@domain.com"
				/>
			</div>

			{!account && (
				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						Temporary Password{' '}
						<span className="text-red-600">*</span>
					</label>
					<Input
						className="bg-white text-base font-semibold text-foreground"
						type="password"
						name="temporaryPassword"
						required
						placeholder="Password"
					/>
				</div>
			)}

			<div className="flex w-full flex-row gap-20">
				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						Education Level <span className="text-red-600">*</span>
					</label>
					<EducationLevelPopover
						educationLevels={educationLevels}
						value={educationLevel}
						onChange={setEducationLevel}
					/>
				</div>

				<div className="flex w-full flex-col items-start gap-2">
					<label className="text-xl font-semibold text-foreground">
						Role <span className="text-red-600">*</span>
					</label>
					<RoleSelectionPopover
						roles={roles}
						value={role}
						onChange={setRole}
					/>
				</div>
			</div>
		</form>
	);
};

export default AccountEditor;
