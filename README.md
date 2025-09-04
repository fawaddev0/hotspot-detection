# Hotspot Detection

In order to train YOLO model we will have to go through several steps

1. Dataset labelling
2. Training model
3. Fine tunning
4. Inference

# 0 - Overall workflow

1. Label dataset using labelstudio and export it
2. Fix the images issue if you havent already by renaming them to gif first and then convertint to jpg images
3. Train & Fine-tune model using `updated_final_training.ipynb` notebook
4. Run inference using  `inference.ipynb` notebook

# 1 - Dataset labeling

## Fixing Images

The provided images were GIF and for some reasons they had `.jpg` extension. Since YOLO does not accept GIF images I have created 2 scripts to resolve these issues. These scripts are included in the `Scripts` folder.

Just copy these scripts in the images folder and run in this order

1. Rename to GIF
2. Convert GIF to JPG

## Installing Label studio

To start labeling your dataset you need to use `label-studio`. You can setup label studio as follows:

```bash
# Create a virtual environment
mkdir myproject && cd myproject
python3 -m venv venv
```

This will create a virtual environment inside **myproject** folder. Then activate your virtual environment and install labelstudio with pip

```bash
source venv/bin/activate
pip install label-studio
```

Start labelstudio with this command:

```bash
label-studio start
```

Now you can access label-studio webui on [`localhost:8080`](http://localhost:8080) 

## Setting up Labelstudio

After starting labelstudio, the first thing you need to do is to create an account. You can choose anything as email and password. I used [`fake@email.com`](mailto:fake@email.com) and `123123` as password.

After logging in, create a new project:

1. Click on the **create project**  button and give it a name
2. Then go to **Labelling Setup** tab and select **Object Detection With Bounding Boxes** template
3. Remove the existing labels of Airplane and Car
4. Then add your labels (or you can say hotspots like h1, h2, h3, h4,……and so on). Make sure that each label is on a newline. See image below
5. Click **save**

![image.png](readme_image/image.png)

## Connecting AWS S3 Bucket

In order to import our dataset in labelstudio we need to connect it to a storage. We can upload images manually but labelstudio does not allow you to import more than 100 images at a time. So its better to use a cloud storage, it will help us in future as well.

To connect to amazon s3 bucket, you need to:

1. Create an S3 bucket
2. Setup IAM user and user groups and create an `access key` and a `secret key`
3. Now go to your labelstudio project Settings > Cloud Storage > Add Source Storage
4. Select AWS S3 from dropdown and enter the following:
    1. bucket name
    2. region
    3. access key
    4. secret key
5. Click on **Check Connection** to make sure that it is connected
6. Click **Add Storage** button to finish setting up aws s3
7. After you have added the storage, click **Sync Storage** button to import images from s3 bucket

Now you can start labeling your dataset

## Labelling

To label dataset, open your project, click any image and then start drawing boxes around the hotspots using their appropirate classes, like h1 for drawing boxes around “1” hotspot marks

## Exporting data

In order to use the labelled data in training model export it with this option **YOLO With Images**

## Using Pretrained Model for pre-labelling dataset

If you want to use the pretrained model for pre-labelling dataset, you can use the `updated_predictions_using_python.ipynb` notebook. All details are included in the file

# 2 - Training Model

See `updated_final_training_model.ipynb` notebook

# 3 - Fine tunning Model

Fine-tunning involves training model on classes that are not detected or have very low accuracy (weak classes).

It is well discussed in `updated_final_training_model.ipynb` notebook

# 4 - Inference

Now its time to run inference with our trained model. See `inference.ipynb` notebook for full details

# Watermark Removal

In order to remove watermarks from images we will be using

1. Picwish API
2. Flask server
3. Ngrok

To start watermark remove process:

1. Run [`server.py`](http://server.py) 
2. Expose the server to internet using ngrok so that Picwish API can make callback requests
3. Copy the ngrok URL and paste it inside the `watermark_remove.py` file
4. Then copy your picwish API key in `watermark_remove.py` file
5. Run the `watermark_remove.py`

```bash
python3 server.py                 # Run server
ngrok http 5000                   # Expose server through ngrok
python3 watermark_remove.py       # Run watermark remove file
```
