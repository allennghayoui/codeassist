'use client';

import { EducationLevelType, RoleType } from '@/lib/types/entity-types';

import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import AddAccountBatchTabContent from './add-account-batch-tab-content';
import AddSingleAccountTabContent from './add-single-account-tab-content';
import { Toaster } from 'sonner';
import AccountEditor from './account-editor';

interface NewAccountEditorProps {
	roles: RoleType[];
	educationLevels: EducationLevelType[];
}

const NewAccountEditor = ({
	roles,
	educationLevels
}: NewAccountEditorProps) => {
	return (
		<div>
			<Tabs className="w-fit" defaultValue="single">
				<TabsList className="w-full">
					<TabsTrigger className="w-full" value="single">
						Single
					</TabsTrigger>
					<TabsTrigger className="w-full" value="batch">
						Batch
					</TabsTrigger>
				</TabsList>

				<TabsContent className="w-[40rem]" value="single">
					<AddSingleAccountTabContent>
						<AccountEditor
							roles={roles}
							educationLevels={educationLevels}
						/>
					</AddSingleAccountTabContent>
				</TabsContent>

				<TabsContent className="w-[40rem]" value="batch">
					<AddAccountBatchTabContent />
				</TabsContent>
			</Tabs>
		</div>
	);
};

export default NewAccountEditor;
