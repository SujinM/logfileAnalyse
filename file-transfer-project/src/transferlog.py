# File: /transferlog_project/transferlog_project/src/transferlog.py

import subprocess
import os
import argparse
import datetime
import sys

def transfer_data_log(source, destination, log_file, rsync_options=None, dry_run=False):
    """
    Transfers data from source to destination using rsync and logs the transfer.

    Args:
        source (str): The source directory or file.
        destination (str): The destination directory.
        log_file (str): The path to the log file.
        rsync_options (list, optional): A list of additional rsync options. Defaults to None.
        dry_run (bool, optional): If True, performs a dry run (no actual transfer). Defaults to False.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        # Ensure the destination directory exists
        os.makedirs(destination, exist_ok=True)

        # Construct the rsync command
        rsync_command = ["rsync", "-avz"]  # -a (archive), -v (verbose), -z (compress)

        if rsync_options:
            rsync_command.extend(rsync_options)  # Add any additional options

        if dry_run:
            rsync_command.append("-n")  # Add -n for dry run

        rsync_command.extend([source, destination])

        # Log the rsync command
        log_message = f"{timestamp} - rsync command: {' '.join(rsync_command)}\n"
        with open(log_file, "a") as f:
            f.write(log_message)
        print(f"Executing: {' '.join(rsync_command)}") # Print the command

        if not dry_run:
            # Execute the rsync command
            result = subprocess.run(rsync_command, capture_output=True, text=True, check=True)

            # Log the successful transfer
            log_message = f"{timestamp} - Transfer successful: {source} -> {destination}\n{result.stdout}\n{result.stderr}\n"
            with open(log_file, "a") as f:
                f.write(log_message)
            print(f"Transfer from {source} to {destination} successful. Log written to {log_file}")
        else:
            print(f"Dry run complete. No data transferred. Log written to {log_file}")
            log_message = f"{timestamp} - Dry run complete: {source} -> {destination}\n"
            with open(log_file, "a") as f:
                f.write(log_message)

    except subprocess.CalledProcessError as e:
        # Log the rsync error
        error_message = f"{timestamp} - Transfer failed: {source} -> {destination}\n{e.stderr}\n"
        with open(log_file, "a") as f:
            f.write(error_message)
        print(f"Transfer from {source} to {destination} failed. Log written to {log_file}")
        print(f"Error: {e}")
        sys.exit(1)  # Exit with a non-zero exit code to indicate failure

    except Exception as e:
        # Catch other potential errors
        error_message = f"{timestamp} - An unexpected error occurred: {e}\n"
        with open(log_file, "a") as f:
            f.write(error_message)
        print(f"An unexpected error occurred. Log written to {log_file}")
        print(f"Error: {e}")
        sys.exit(1) # Exit with a non-zero exit code

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transfer data using rsync and log the transfer.")
    parser.add_argument("source", help="Source directory or file.")
    parser.add_argument("destination", help="Destination directory.")
    parser.add_argument("log_file", help="Path to the log file.")
    parser.add_argument("--rsync-options", nargs='*', help="Additional rsync options (e.g., --delete).")  # Allows multiple options
    parser.add_argument("--dry-run", action="store_true", help="Perform a dry run (no actual transfer).")

    args = parser.parse_args()

    transfer_data_log(args.source, args.destination, args.log_file, args.rsync_options, args.dry_run)