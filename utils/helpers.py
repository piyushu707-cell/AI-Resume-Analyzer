import os


def save_uploaded_file(
        uploaded_file,
        upload_folder
):

    os.makedirs(
        upload_folder,
        exist_ok=True
    )

    file_path = os.path.join(
        upload_folder,
        uploaded_file.name
    )

    with open(
            file_path,
            "wb"
    ) as f:

        f.write(
            uploaded_file.getbuffer()
        )

    return file_path