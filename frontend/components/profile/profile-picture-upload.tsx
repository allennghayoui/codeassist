'use client';

import { UploadButton } from '@/lib/uploadthing';
import { Avatar, AvatarFallback, AvatarImage } from '../ui/avatar';
import { SetStateAction } from 'react';
import ActionButton from '../action-button';
import { checkForUploadthingPrefix, getNameInitials } from '@/lib/utils';
import { AccountType } from '@/lib/types/entity-types';
import { saveProfile } from '@/app/(actions)/account-actions';
import { toast } from 'sonner';
import React from 'react';

interface ProfilePictureUploadProps {
	imageSrc?: string;
	profileInformation: AccountType;
	setFileUri: (fileUri: string) => void;
	setIsUploading: (isUploading: SetStateAction<boolean>) => void;
}

const ProfilePictureUpload = ({
	imageSrc,
	profileInformation,
	setFileUri,
	setIsUploading
}: ProfilePictureUploadProps) => {
	return (
		<div className="flex w-full flex-col items-center gap-2">
			<Avatar className="size-32">
				<AvatarFallback>
					{getNameInitials(
						profileInformation.firstName,
						profileInformation.lastName
					)}
				</AvatarFallback>
				<AvatarImage src={imageSrc} />
			</Avatar>
			{imageSrc && checkForUploadthingPrefix(imageSrc) ? (
				<ActionButton
					text={'Remove'}
					formId={'deleteProfilePictureForm'}
					disabledText={'Removing...'}
				/>
			) : (
				<UploadButton
					className="ut-button:bg-primary ut-button:text-primary-foreground ut-button:focus-within:ring-0 ut-button:focus-within:ring-offset-0 ut-button:hover:bg-white ut-button:hover:text-foreground ut-allowed-content:hidden"
					endpoint="imageUploader"
					onBeforeUploadBegin={files => {
						setIsUploading(true);
						return files;
					}}
					onClientUploadComplete={async uploadedFiles => {
						setFileUri(uploadedFiles[0].url);

						const formData = new FormData();

						formData.set('firstName', profileInformation.firstName);
						formData.set('lastName', profileInformation.lastName);
						formData.set(
							'dateOfBirth',
							profileInformation.dateOfBirth
						);
						formData.set('profilePictureUri', uploadedFiles[0].url);

						const result = await saveProfile(
							formData,
							profileInformation
						);

						if (result?.error) {
							toast.error(result.error);
							return;
						}

						toast.success('Saved successfully!');

						setIsUploading(false);
					}}
				/>
			)}
		</div>
	);
};

export default ProfilePictureUpload;
