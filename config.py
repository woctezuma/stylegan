# Copyright (c) 2019, NVIDIA CORPORATION. All rights reserved.
#
# This work is licensed under the Creative Commons Attribution-NonCommercial
# 4.0 International License. To view a copy of this license, visit
# http://creativecommons.org/licenses/by-nc/4.0/ or send a letter to
# Creative Commons, PO Box 1866, Mountain View, CA 94042, USA.

"""Global configuration."""

#----------------------------------------------------------------------------
# Paths.

result_dir = 'results'
data_dir = 'datasets'
cache_dir = 'cache'
run_dir_ignore = ['results', 'datasets', 'cache']

#----------------------------------------------------------------------------
# Training settings. These defaults start from scratch; override them in an
# uncommitted config_local.py (see config_local.py.example).

train_dataset_tfrecord_dir = None # e.g. 'stylegan'; None = select a dataset in train.py.
train_dataset_resolution = None   # e.g. 256; None = full resolution.
train_mirror_augment = False
train_desc_suffix = ''            # e.g. '-steam'; appended to the run description.
resume_run_id = None              # e.g. 'results/00009-sgan-steam-1gpu'; None = start from scratch.
resume_kimg = None                # None = derive from the snapshot filename.
resume_time = None                # None = read total_time.txt from the previous run dir.
metric_snapshot_ticks = 1         # Run metrics every N network snapshots.

# Optional local overrides (config_local.py is listed in .gitignore).
try:
    from config_local import * # pylint: disable=wildcard-import
except ImportError:
    pass

#----------------------------------------------------------------------------
