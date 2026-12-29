"""Zone views, clean views and cards in one load of the model. MIT.   OAMR_ONLYZ=Z2 for one zone, OAMR_ONLYV=0,2 for single zone views"""
import render, clean
render.main('zones,cards'); clean.main()
