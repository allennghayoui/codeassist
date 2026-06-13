'use client';

import {  useState } from 'react';

import {
	Dialog,
	DialogClose,
	DialogContent,
	DialogFooter,
	DialogTrigger
} from '../ui/dialog';
import {
	Tooltip,
	TooltipContent,
	TooltipProvider,
	TooltipTrigger
} from '../ui/tooltip';
import { Input } from '../ui/input';
import { toast } from 'sonner';

import ProfilePictureUpload from './profile-picture-upload';

import { saveProfile } from '@/app/(actions)/account-actions';

import { checkForUploadthingPrefix, checkPermission } from '@/lib/utils';

import { AccountType } from '@/lib/types/entity-types';
import { deleteFile } from '@/app/(actions)/file-upload-actions';
import ActionButton from '../action-button';
import { Button } from '@/components/ui/button';

interface ProfileInformationEditorProps {
	profileInformation: AccountType;
}

const ProfileInformationEditor = ({
	profileInformation
}: ProfileInformationEditorProps) => {
	const [profilePictureUri, setProfilePictureUri] = useState<
		string | undefined
	>(profileInformation.profilePictureUri);

	const [isUploading, setIsUploading] = useState(false);

	const hasCreateAccountPermission = checkPermission(
		'MANAGE_USERS',
		profileInformation.role.permissions
	);

	return (
		<Dialog>
			<DialogTrigger asChild>
				<Button className="w-40">Edit</Button>
			</DialogTrigger>
			<DialogContent className="flex h-fit w-[50rem] flex-col items-center bg-card text-foreground">
				<DialogClose className="text-muted-foreground" />
				<form
					id="saveProfileForm"
					className="flex w-full flex-col items-center px-10"
					action={async formData => {
						formData.set(
							'profilePictureUri',
							profileInformation.profilePictureUri as string
						);

						const result = await saveProfile(
							formData,
							profileInformation
						);

						if (result?.error) {
							toast.error(result.error);
							return;
						}

						toast.success('Saved successfully');
					}}
				>
					<div className="flex w-full flex-col items-center gap-6">
						<ProfilePictureUpload
							setFileUri={setProfilePictureUri}
							profileInformation={profileInformation}
							imageSrc={profilePictureUri}
							setIsUploading={setIsUploading}
						/>
						<div className="grid w-full grid-cols-2 items-center gap-x-10 gap-y-4">
							<div className="w-full">
								<label className="font-semibold">
									First Name
								</label>
								<Input
									required
									type="text"
									name="firstName"
									className="bg-white text-lg font-semibold text-foreground"
									defaultValue={profileInformation.firstName}
								/>
							</div>
							<div className="w-full">
								<label className="font-semibold">
									Last Name
								</label>
								<Input
									required
									type="text"
									name="lastName"
									className="bg-white text-lg font-semibold text-foreground"
									defaultValue={profileInformation.lastName}
								/>
							</div>
							<div className="w-full">
								<label className="font-semibold">
									Date of Birth
								</label>
								<Input
									required
									type="date"
									name="dateOfBirth"
									className="flex items-center bg-white text-center text-lg font-semibold text-foreground"
									defaultValue={
										profileInformation.dateOfBirth
									}
								/>
							</div>
							<div className="w-full">
								<label className="font-semibold">Email</label>
								<TooltipProvider>
									<Tooltip>
										<TooltipTrigger className="w-full">
											<Input
												type="text"
												name="email"
												disabled={true}
												className="bg-white text-lg font-semibold text-foreground"
												defaultValue={
													profileInformation.email
												}
											/>
										</TooltipTrigger>
										<TooltipContent className="bg-white text-foreground">
											{hasCreateAccountPermission ? (
												<p>
													This field can only be
													changed from the accounts
													page
												</p>
											) : (
												<p>
													This field can only be
													changed by your insititution
													admin
												</p>
											)}
										</TooltipContent>
									</Tooltip>
								</TooltipProvider>
							</div>
						</div>

						<div className="flex w-full items-center gap-x-10">
							<div className="w-full">
								<label className="font-semibold">Role</label>
								<TooltipProvider>
									<Tooltip>
										<TooltipTrigger className="w-full">
											<Input
												type="text"
												name="role"
												disabled={true}
												className="bg-white text-lg font-semibold text-foreground"
												defaultValue={
													profileInformation.role.name
												}
											/>
										</TooltipTrigger>
										<TooltipContent className="bg-white text-foreground">
											{hasCreateAccountPermission ? (
												<p>
													This field can only be
													changed from the account
													editor in the accounts page
												</p>
											) : (
												<p>
													This field can only be
													changed by your insititution
													admin
												</p>
											)}
										</TooltipContent>
									</Tooltip>
								</TooltipProvider>
							</div>

							<div className="w-full">
								<label className="font-semibold">
									Education Level
								</label>
								<TooltipProvider>
									<Tooltip>
										<TooltipTrigger className="w-full">
											<Input
												type="text"
												name="educationLevel"
												disabled={true}
												className="bg-white text-lg font-semibold text-foreground"
												defaultValue={
													profileInformation
														.educationLevel.name
												}
											/>
										</TooltipTrigger>
										<TooltipContent className="bg-white text-foreground">
											{hasCreateAccountPermission ? (
												<p>
													This field can only be
													changed from the account
													editor in the accounts page
												</p>
											) : (
												<p>
													This field can only be
													changed by your insititution
													admin
												</p>
											)}
										</TooltipContent>
									</Tooltip>
								</TooltipProvider>
							</div>
						</div>
						<div className="w-full">
							<label className="font-semibold">Institution</label>
							<TooltipProvider>
								<Tooltip>
									<TooltipTrigger className="w-full">
										<Input
											type="text"
											name="institution"
											disabled={true}
											className="bg-white text-lg font-semibold text-foreground"
											defaultValue={
												profileInformation.institution
													.name
											}
										/>
									</TooltipTrigger>
									<TooltipContent className="bg-white text-foreground">
										<p>
											To change this field an institution
											admin must contact the CodeAssist
											team
										</p>
									</TooltipContent>
								</Tooltip>
							</TooltipProvider>
						</div>
					</div>
				</form>
				<form
					id="deleteProfilePictureForm"
					action={async formData => {
						if (checkForUploadthingPrefix(profilePictureUri)) {
							await deleteFile(profilePictureUri);

							setProfilePictureUri(undefined);

							formData.set(
								'firstName',
								profileInformation.firstName
							);
							formData.set(
								'lastName',
								profileInformation.lastName
							);
							formData.set(
								'dateOfBirth',
								profileInformation.dateOfBirth
							);


							const result = await saveProfile(
								formData,
								profileInformation
							);

							if (result?.error) toast.error(result.error);

							toast.success(result.message);
						}
					}}
				></form>
				<DialogFooter>
					<ActionButton
						disabled={isUploading}
						text="Save"
						formId="saveProfileForm"
						disabledText="Saving..."
					/>
				</DialogFooter>
			</DialogContent>
		</Dialog>
	);
};

export default ProfileInformationEditor;
