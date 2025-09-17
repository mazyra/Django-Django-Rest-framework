import aiofiles
from django.shortcuts import render

from .forms import UploadFileForm


async def handle_uploaded_file(file):
    """awaitable function to upload a file and put it in media folder"""
    async with aiofiles.open(f"media/{file.name}", "wb+") as destination:
        for chunk in file.chunks():
            await destination.write(chunk)


async def upload(request):
    if request.method == 'GET':
        form = UploadFileForm()
        return render(request, 'upload.html', {'form' : form})
    elif request.method == 'POST':
        form = UploadFileForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            file = request.FILES['file']
            await handle_uploaded_file(file)

            context = {
                'form' : form,
                'success' : True,
            }
            return render(request, 'upload.html', context)
        
        return render(request, 'upload.html', {'form' : form})
