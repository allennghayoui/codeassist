'use client';

import { AccountType } from '@/lib/types/entity-types';
import AccountSearchResultTable from './account-search-result-table';
import { fetchAccountByEmail } from '@/lib/fetch-data/fetch-account';
import { toast } from 'sonner';
import { Input } from '@/components/ui/input';
import ActionButton from '@/components/action-button';

interface AccountSearchProps {
	account?: AccountType;
	setAccount: (account: AccountType) => void;
	isAccountSelected: boolean;
	setIsAccountSelected: (
		isAccountSelected: React.SetStateAction<boolean>
	) => void;
}

const AccountSearch = ({
	account,
	isAccountSelected,
	setAccount,
	setIsAccountSelected
}: AccountSearchProps) => {
	const handleChangeIsAccountSelected = () => {
		setIsAccountSelected(previousState => !previousState);
	};

	return (
		<>
			<form
				action={async formData => {
					const accountEmail = formData.get('accountEmail') as string;

					if (accountEmail) {
						const result = await fetchAccountByEmail(accountEmail);

						if (result?.error) {
							toast.error(result.error);
							return;
						}

						setAccount(result);
						setIsAccountSelected(false);
					} else {
						toast.error('You must provide an email address!');
						return;
					}
				}}
				id="accountSearchForm"
			>
				<label>Account Email</label>
				<div className="flex w-full items-center justify-between gap-6">
					<Input
						className="bg-white text-foreground"
						placeholder="Email"
						name="accountEmail"
						form="accountSearchForm"
						type="text"
						id="accountEmailInput"
						required
					/>

					<ActionButton
						text="Search"
						formId="accountSearchForm"
						disabledText="Searching..."
					/>
				</div>
			</form>

			<div className="flex min-h-40 w-full items-center rounded-md bg-white px-2 text-foreground">
				{account ? (
					<div className="flex h-fit w-full">
						<AccountSearchResultTable
							account={account}
							isAccountSelected={isAccountSelected}
							onChangeAccountSelection={
								handleChangeIsAccountSelected
							}
						/>
					</div>
				) : (
					<h3 className="mx-auto">
						Your search results will appear here.
					</h3>
				)}
			</div>
		</>
	);
};

export default AccountSearch;
