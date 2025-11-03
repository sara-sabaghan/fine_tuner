# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.8.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QCheckBox, QComboBox,
    QFormLayout, QFrame, QGridLayout, QGroupBox,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QMenuBar,
    QPushButton, QRadioButton, QSizePolicy, QSpacerItem,
    QSpinBox, QStatusBar, QTabWidget, QTableView,
    QTableWidget, QTableWidgetItem, QTextBrowser, QTextEdit,
    QToolButton, QVBoxLayout, QWidget)
import assets_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 700)
        MainWindow.setStyleSheet(u"background-color: #070C27;\n"
"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setEnabled(True)
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.topFrame = QFrame(self.centralwidget)
        self.topFrame.setObjectName(u"topFrame")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.topFrame.sizePolicy().hasHeightForWidth())
        self.topFrame.setSizePolicy(sizePolicy)
        self.topFrame.setMinimumSize(QSize(0, 50))
        self.topFrame.setMaximumSize(QSize(16777215, 50))
        self.topFrame.setStyleSheet(u"background-color: #F7F8FA;\n"
"border:1px solid #D7D7D9;\n"
"QPushButton {\n"
"	border: 0px;\n"
"}")
        self.topFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.horizontalLayout_14 = QHBoxLayout(self.topFrame)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(-1, 6, -1, 6)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.horizontalLayout_14.addItem(self.horizontalSpacer)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_3)

        self.label_6 = QLabel(self.topFrame)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"QLabel {\n"
"    color: #070C27;\n"
"    font-family: \"Segoe UI Semibold\";\n"
"    font-size: 22px;\n"
"    font-weight: bold;\n"
"    letter-spacing: 1px;\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}\n"
"")

        self.horizontalLayout_14.addWidget(self.label_6)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_2)

        self.help_btn = QPushButton(self.topFrame)
        self.help_btn.setObjectName(u"help_btn")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.help_btn.sizePolicy().hasHeightForWidth())
        self.help_btn.setSizePolicy(sizePolicy1)
        self.help_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.help_btn.setStyleSheet(u"border: 0px;")
        icon = QIcon()
        icon.addFile(u":/icons/icons/help_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.help_btn.setIcon(icon)
        self.help_btn.setIconSize(QSize(22, 22))

        self.horizontalLayout_14.addWidget(self.help_btn)

        self.minimize_btn = QPushButton(self.topFrame)
        self.minimize_btn.setObjectName(u"minimize_btn")
        sizePolicy1.setHeightForWidth(self.minimize_btn.sizePolicy().hasHeightForWidth())
        self.minimize_btn.setSizePolicy(sizePolicy1)
        self.minimize_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.minimize_btn.setStyleSheet(u"border: 0px;")
        icon1 = QIcon()
        icon1.addFile(u":/icons/icons/minus_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.minimize_btn.setIcon(icon1)
        self.minimize_btn.setIconSize(QSize(20, 20))

        self.horizontalLayout_14.addWidget(self.minimize_btn)

        self.maximize_btn = QPushButton(self.topFrame)
        self.maximize_btn.setObjectName(u"maximize_btn")
        sizePolicy1.setHeightForWidth(self.maximize_btn.sizePolicy().hasHeightForWidth())
        self.maximize_btn.setSizePolicy(sizePolicy1)
        self.maximize_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.maximize_btn.setStyleSheet(u"border: 0px;")
        icon2 = QIcon()
        icon2.addFile(u":/icons/icons/maximize_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.maximize_btn.setIcon(icon2)
        self.maximize_btn.setIconSize(QSize(25, 25))

        self.horizontalLayout_14.addWidget(self.maximize_btn)

        self.close_btn = QPushButton(self.topFrame)
        self.close_btn.setObjectName(u"close_btn")
        sizePolicy1.setHeightForWidth(self.close_btn.sizePolicy().hasHeightForWidth())
        self.close_btn.setSizePolicy(sizePolicy1)
        self.close_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.close_btn.setStyleSheet(u"border: 0px;")
        icon3 = QIcon()
        icon3.addFile(u":/icons/icons/close_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.close_btn.setIcon(icon3)
        self.close_btn.setIconSize(QSize(18, 18))

        self.horizontalLayout_14.addWidget(self.close_btn)


        self.verticalLayout.addWidget(self.topFrame)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(151, 61))
        self.label.setPixmap(QPixmap(u":/images/images/dorsa_logo_white.png"))
        self.label.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.label)

        self.horizontalSpacer_4 = QSpacerItem(200, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_4)

        self.autoRunninglb = QLabel(self.centralwidget)
        self.autoRunninglb.setObjectName(u"autoRunninglb")
        self.autoRunninglb.setMinimumSize(QSize(200, 0))
        self.autoRunninglb.setStyleSheet(u"color: rgb(245, 121, 0);\n"
"font: 14pt \"Ubuntu\";")

        self.horizontalLayout_3.addWidget(self.autoRunninglb)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_8)

        self.btnRunAuto = QPushButton(self.centralwidget)
        self.btnRunAuto.setObjectName(u"btnRunAuto")
        self.btnRunAuto.setMinimumSize(QSize(100, 30))
        self.btnRunAuto.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnRunAuto.setStyleSheet(u"color: #FFFFFF;\n"
"background-color: rgb(47, 51, 84);\n"
"font-size: 16px;\n"
"")

        self.horizontalLayout_3.addWidget(self.btnRunAuto)

        self.btnStopAuto = QPushButton(self.centralwidget)
        self.btnStopAuto.setObjectName(u"btnStopAuto")
        self.btnStopAuto.setMinimumSize(QSize(100, 30))
        self.btnStopAuto.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnStopAuto.setStyleSheet(u"color: #FFFFFF;\n"
"background-color: rgb(47, 51, 84);\n"
"font-size: 16px;\n"
"")

        self.horizontalLayout_3.addWidget(self.btnStopAuto)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_6)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.rightLayout = QVBoxLayout()
        self.rightLayout.setObjectName(u"rightLayout")

        self.horizontalLayout.addLayout(self.rightLayout)

        self.tabPanel = QTabWidget(self.centralwidget)
        self.tabPanel.setObjectName(u"tabPanel")
        self.tabPanel.setEnabled(True)
        self.tabPanel.setMinimumSize(QSize(450, 0))
        self.tabPanel.setMaximumSize(QSize(500, 16777215))
        self.tabPanel.setStyleSheet(u"color: #FFFFFF;\n"
"background-color: rgb(47, 51, 84);\n"
"font-size: 16px;\n"
"")
        self.tabPanel.setTabPosition(QTabWidget.TabPosition.North)
        self.tabModel = QWidget()
        self.tabModel.setObjectName(u"tabModel")
        self.modelLayout = QVBoxLayout(self.tabModel)
        self.modelLayout.setObjectName(u"modelLayout")
        self.verticalSpacer_4 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.modelLayout.addItem(self.verticalSpacer_4)

        self.modelForm = QFormLayout()
        self.modelForm.setObjectName(u"modelForm")
        self.lblTrainScratch = QLabel(self.tabModel)
        self.lblTrainScratch.setObjectName(u"lblTrainScratch")

        self.modelForm.setWidget(0, QFormLayout.LabelRole, self.lblTrainScratch)

        self.rbyolon = QRadioButton(self.tabModel)
        self.rbyolon.setObjectName(u"rbyolon")
        self.rbyolon.setStyleSheet(u"\n"
"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"")
        self.rbyolon.setChecked(True)

        self.modelForm.setWidget(1, QFormLayout.LabelRole, self.rbyolon)

        self.rbyolol = QRadioButton(self.tabModel)
        self.rbyolol.setObjectName(u"rbyolol")
        self.rbyolol.setStyleSheet(u"\n"
"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"")

        self.modelForm.setWidget(1, QFormLayout.FieldRole, self.rbyolol)

        self.rbyolos = QRadioButton(self.tabModel)
        self.rbyolos.setObjectName(u"rbyolos")
        self.rbyolos.setStyleSheet(u"\n"
"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"")

        self.modelForm.setWidget(2, QFormLayout.LabelRole, self.rbyolos)

        self.rbyolox = QRadioButton(self.tabModel)
        self.rbyolox.setObjectName(u"rbyolox")
        self.rbyolox.setStyleSheet(u"\n"
"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"")

        self.modelForm.setWidget(2, QFormLayout.FieldRole, self.rbyolox)

        self.rbyolom = QRadioButton(self.tabModel)
        self.rbyolom.setObjectName(u"rbyolom")
        self.rbyolom.setStyleSheet(u"\n"
"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"")

        self.modelForm.setWidget(3, QFormLayout.LabelRole, self.rbyolom)

        self.cbTrainFromScratch = QCheckBox(self.tabModel)
        self.cbTrainFromScratch.setObjectName(u"cbTrainFromScratch")
        self.cbTrainFromScratch.setStyleSheet(u"QCheckBox::indicator {\n"
"    width: 14px;\n"
"    height: 14px;\n"
"    border: 1px solid white;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked:enabled {\n"
"	image: url(:/icons/icons/tick_icon.png);\n"
"}\n"
"")

        self.modelForm.setWidget(0, QFormLayout.FieldRole, self.cbTrainFromScratch)


        self.modelLayout.addLayout(self.modelForm)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.modelLayout.addItem(self.verticalSpacer_2)

        self.groupBox_3 = QGroupBox(self.tabModel)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setMinimumSize(QSize(0, 80))
        self.horizontalLayout_5 = QHBoxLayout(self.groupBox_3)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.lePretrainedPath = QLineEdit(self.groupBox_3)
        self.lePretrainedPath.setObjectName(u"lePretrainedPath")
        self.lePretrainedPath.setReadOnly(True)

        self.horizontalLayout_5.addWidget(self.lePretrainedPath)

        self.btnBrowsePretrained = QToolButton(self.groupBox_3)
        self.btnBrowsePretrained.setObjectName(u"btnBrowsePretrained")
        self.btnBrowsePretrained.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnBrowsePretrained.setStyleSheet(u"QPushButton {\n"
"    background-color: #3498db;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 6px 12px;\n"
"    font-weight: bold;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #2980b9;\n"
"}\n"
"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}")

        self.horizontalLayout_5.addWidget(self.btnBrowsePretrained)


        self.modelLayout.addWidget(self.groupBox_3)

        self.gbFT = QGroupBox(self.tabModel)
        self.gbFT.setObjectName(u"gbFT")
        self.ftLayout = QVBoxLayout(self.gbFT)
        self.ftLayout.setObjectName(u"ftLayout")
        self.rbFeatureExtraction = QRadioButton(self.gbFT)
        self.rbFeatureExtraction.setObjectName(u"rbFeatureExtraction")
        self.rbFeatureExtraction.setStyleSheet(u"\n"
"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"")
        self.rbFeatureExtraction.setChecked(True)

        self.ftLayout.addWidget(self.rbFeatureExtraction)

        self.rbFullFT = QRadioButton(self.gbFT)
        self.rbFullFT.setObjectName(u"rbFullFT")
        self.rbFullFT.setStyleSheet(u"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}")

        self.ftLayout.addWidget(self.rbFullFT)

        self.rbLayerWise = QRadioButton(self.gbFT)
        self.rbLayerWise.setObjectName(u"rbLayerWise")
        self.rbLayerWise.setStyleSheet(u"\n"
"QRadioButton:disabled {\n"
"    color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"")

        self.ftLayout.addWidget(self.rbLayerWise)


        self.modelLayout.addWidget(self.gbFT)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.modelLayout.addItem(self.verticalSpacer_3)

        self.tabPanel.addTab(self.tabModel, "")
        self.tabDataset = QWidget()
        self.tabDataset.setObjectName(u"tabDataset")
        self.datasetLayout = QVBoxLayout(self.tabDataset)
        self.datasetLayout.setObjectName(u"datasetLayout")
        self.datasetForm = QFormLayout()
        self.datasetForm.setObjectName(u"datasetForm")
        self.datasetForm.setLabelAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.groupBox_2 = QGroupBox(self.tabDataset)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setMinimumSize(QSize(0, 80))
        self.horizontalLayout_4 = QHBoxLayout(self.groupBox_2)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.leDatasetPath = QLineEdit(self.groupBox_2)
        self.leDatasetPath.setObjectName(u"leDatasetPath")
        self.leDatasetPath.setReadOnly(True)

        self.horizontalLayout_4.addWidget(self.leDatasetPath)

        self.btnBrowseDataset = QToolButton(self.groupBox_2)
        self.btnBrowseDataset.setObjectName(u"btnBrowseDataset")
        self.btnBrowseDataset.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_4.addWidget(self.btnBrowseDataset)


        self.datasetForm.setWidget(0, QFormLayout.FieldRole, self.groupBox_2)

        self.tbDatasetStats = QTextBrowser(self.tabDataset)
        self.tbDatasetStats.setObjectName(u"tbDatasetStats")
        self.tbDatasetStats.setMinimumSize(QSize(0, 380))
        self.tbDatasetStats.setOpenLinks(False)

        self.datasetForm.setWidget(1, QFormLayout.FieldRole, self.tbDatasetStats)


        self.datasetLayout.addLayout(self.datasetForm)

        self.tabPanel.addTab(self.tabDataset, "")
        self.tabYaml = QWidget()
        self.tabYaml.setObjectName(u"tabYaml")
        self.yamlLayout = QVBoxLayout(self.tabYaml)
        self.yamlLayout.setObjectName(u"yamlLayout")
        self.yamlForm = QFormLayout()
        self.yamlForm.setObjectName(u"yamlForm")
        self.lblYamlPath = QLabel(self.tabYaml)
        self.lblYamlPath.setObjectName(u"lblYamlPath")

        self.yamlForm.setWidget(0, QFormLayout.LabelRole, self.lblYamlPath)

        self.yamlPathLayout = QHBoxLayout()
        self.yamlPathLayout.setObjectName(u"yamlPathLayout")
        self.leYamlPath = QLineEdit(self.tabYaml)
        self.leYamlPath.setObjectName(u"leYamlPath")
        self.leYamlPath.setReadOnly(True)

        self.yamlPathLayout.addWidget(self.leYamlPath)

        self.btnBrowseYaml = QToolButton(self.tabYaml)
        self.btnBrowseYaml.setObjectName(u"btnBrowseYaml")
        self.btnBrowseYaml.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.yamlPathLayout.addWidget(self.btnBrowseYaml)


        self.yamlForm.setLayout(0, QFormLayout.FieldRole, self.yamlPathLayout)

        self.lblNc = QLabel(self.tabYaml)
        self.lblNc.setObjectName(u"lblNc")

        self.yamlForm.setWidget(1, QFormLayout.LabelRole, self.lblNc)

        self.lblClasses = QLabel(self.tabYaml)
        self.lblClasses.setObjectName(u"lblClasses")

        self.yamlForm.setWidget(2, QFormLayout.LabelRole, self.lblClasses)

        self.classesLayout = QVBoxLayout()
        self.classesLayout.setObjectName(u"classesLayout")
        self.lwClasses = QListWidget(self.tabYaml)
        self.lwClasses.setObjectName(u"lwClasses")

        self.classesLayout.addWidget(self.lwClasses)

        self.addClassLayout = QHBoxLayout()
        self.addClassLayout.setObjectName(u"addClassLayout")
        self.leNewClass = QLineEdit(self.tabYaml)
        self.leNewClass.setObjectName(u"leNewClass")

        self.addClassLayout.addWidget(self.leNewClass)

        self.btnAddClass = QPushButton(self.tabYaml)
        self.btnAddClass.setObjectName(u"btnAddClass")
        self.btnAddClass.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.addClassLayout.addWidget(self.btnAddClass)

        self.btnRemoveClass = QPushButton(self.tabYaml)
        self.btnRemoveClass.setObjectName(u"btnRemoveClass")
        self.btnRemoveClass.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.addClassLayout.addWidget(self.btnRemoveClass)


        self.classesLayout.addLayout(self.addClassLayout)


        self.yamlForm.setLayout(2, QFormLayout.FieldRole, self.classesLayout)

        self.sbNc = QSpinBox(self.tabYaml)
        self.sbNc.setObjectName(u"sbNc")
        self.sbNc.setReadOnly(True)
        self.sbNc.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.sbNc.setMinimum(0)
        self.sbNc.setMaximum(999)
        self.sbNc.setValue(0)

        self.yamlForm.setWidget(1, QFormLayout.FieldRole, self.sbNc)


        self.yamlLayout.addLayout(self.yamlForm)

        self.yamlButtons = QHBoxLayout()
        self.yamlButtons.setObjectName(u"yamlButtons")
        self.btnGenerateYaml = QPushButton(self.tabYaml)
        self.btnGenerateYaml.setObjectName(u"btnGenerateYaml")
        self.btnGenerateYaml.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.yamlButtons.addWidget(self.btnGenerateYaml)

        self.yamlSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.yamlButtons.addItem(self.yamlSpacer)


        self.yamlLayout.addLayout(self.yamlButtons)

        self.generate_yml_lb = QTextBrowser(self.tabYaml)
        self.generate_yml_lb.setObjectName(u"generate_yml_lb")
        self.generate_yml_lb.setMaximumSize(QSize(16777215, 40))

        self.yamlLayout.addWidget(self.generate_yml_lb)

        self.tabPanel.addTab(self.tabYaml, "")
        self.tabTrain = QWidget()
        self.tabTrain.setObjectName(u"tabTrain")
        self.trainLayout = QVBoxLayout(self.tabTrain)
        self.trainLayout.setObjectName(u"trainLayout")
        self.label_2 = QLabel(self.tabTrain)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"font-size: 18px;\n"
"")

        self.trainLayout.addWidget(self.label_2)

        self.cmdPreviewLayout = QFormLayout()
        self.cmdPreviewLayout.setObjectName(u"cmdPreviewLayout")
        self.teCommandPreview = QTextEdit(self.tabTrain)
        self.teCommandPreview.setObjectName(u"teCommandPreview")
        self.teCommandPreview.setMinimumSize(QSize(0, 160))
        self.teCommandPreview.setReadOnly(True)

        self.cmdPreviewLayout.setWidget(1, QFormLayout.SpanningRole, self.teCommandPreview)

        self.lblCmdPreview = QLabel(self.tabTrain)
        self.lblCmdPreview.setObjectName(u"lblCmdPreview")
        self.lblCmdPreview.setStyleSheet(u"color: #FFFFFF;\n"
"background-color: rgb(47, 51, 84);")

        self.cmdPreviewLayout.setWidget(0, QFormLayout.LabelRole, self.lblCmdPreview)


        self.trainLayout.addLayout(self.cmdPreviewLayout)

        self.btnAdjustHparams = QPushButton(self.tabTrain)
        self.btnAdjustHparams.setObjectName(u"btnAdjustHparams")
        self.btnAdjustHparams.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.trainLayout.addWidget(self.btnAdjustHparams)

        self.trainVSpacer = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.trainLayout.addItem(self.trainVSpacer)

        self.trainButtons = QHBoxLayout()
        self.trainButtons.setObjectName(u"trainButtons")
        self.trainSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.trainButtons.addItem(self.trainSpacer)

        self.lb_start_traianing = QLabel(self.tabTrain)
        self.lb_start_traianing.setObjectName(u"lb_start_traianing")
        self.lb_start_traianing.setMinimumSize(QSize(300, 0))

        self.trainButtons.addWidget(self.lb_start_traianing)

        self.btnStartTraining = QPushButton(self.tabTrain)
        self.btnStartTraining.setObjectName(u"btnStartTraining")
        self.btnStartTraining.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.trainButtons.addWidget(self.btnStartTraining)


        self.trainLayout.addLayout(self.trainButtons)

        self.trainButtons_2 = QHBoxLayout()
        self.trainButtons_2.setObjectName(u"trainButtons_2")
        self.trainSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.trainButtons_2.addItem(self.trainSpacer_2)

        self.btnStopTraining = QPushButton(self.tabTrain)
        self.btnStopTraining.setObjectName(u"btnStopTraining")
        self.btnStopTraining.setMinimumSize(QSize(124, 27))
        self.btnStopTraining.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.trainButtons_2.addWidget(self.btnStopTraining)


        self.trainLayout.addLayout(self.trainButtons_2)

        self.verticalSpacer_9 = QSpacerItem(20, 5, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.trainLayout.addItem(self.verticalSpacer_9)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.btnOpenLogFolder = QPushButton(self.tabTrain)
        self.btnOpenLogFolder.setObjectName(u"btnOpenLogFolder")
        self.btnOpenLogFolder.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_9.addWidget(self.btnOpenLogFolder)


        self.trainLayout.addLayout(self.horizontalLayout_9)

        self.lbLog = QLabel(self.tabTrain)
        self.lbLog.setObjectName(u"lbLog")

        self.trainLayout.addWidget(self.lbLog)

        self.verticalSpacer = QSpacerItem(20, 60, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.trainLayout.addItem(self.verticalSpacer)

        self.tabPanel.addTab(self.tabTrain, "")
        self.result_tab = QWidget()
        self.result_tab.setObjectName(u"result_tab")
        self.verticalLayout_5 = QVBoxLayout(self.result_tab)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_9 = QLabel(self.result_tab)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"font: 16pt \"Ubuntu\";")

        self.verticalLayout_5.addWidget(self.label_9)

        self.tbTrainedModels = QTableView(self.result_tab)
        self.tbTrainedModels.setObjectName(u"tbTrainedModels")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(10)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.tbTrainedModels.sizePolicy().hasHeightForWidth())
        self.tbTrainedModels.setSizePolicy(sizePolicy2)
        self.tbTrainedModels.setWordWrap(False)
        self.tbTrainedModels.horizontalHeader().setCascadingSectionResizes(False)
        self.tbTrainedModels.horizontalHeader().setMinimumSectionSize(130)
        self.tbTrainedModels.horizontalHeader().setStretchLastSection(False)
        self.tbTrainedModels.verticalHeader().setMinimumSectionSize(25)
        self.tbTrainedModels.verticalHeader().setStretchLastSection(False)

        self.verticalLayout_5.addWidget(self.tbTrainedModels)

        self.textEdit = QTextEdit(self.result_tab)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setMinimumSize(QSize(0, 200))

        self.verticalLayout_5.addWidget(self.textEdit)

        self.tabPanel.addTab(self.result_tab, "")
        self.tabExport = QWidget()
        self.tabExport.setObjectName(u"tabExport")
        self.tabExport.setAutoFillBackground(False)
        self.verticalLayout_2 = QVBoxLayout(self.tabExport)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.widget = QWidget(self.tabExport)
        self.widget.setObjectName(u"widget")
        self.verticalLayout_3 = QVBoxLayout(self.widget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.groupPaths = QGroupBox(self.widget)
        self.groupPaths.setObjectName(u"groupPaths")
        self.groupPaths.setMinimumSize(QSize(444, 100))
        self.groupPaths.setMaximumSize(QSize(444, 100))
        self.groupPaths.setStyleSheet(u"QLabel:disabled {\n"
"    color:  #1c1c1c;   \n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    border: 1px solid #333;\n"
"    color:  #1c1c1c;   \n"
"}\n"
"\n"
"QLineEdit:disabled {\n"
"    border: 2px solid #333;\n"
"    color:  #1c1c1c;   \n"
"}")
        self.pathsGrid = QGridLayout(self.groupPaths)
        self.pathsGrid.setObjectName(u"pathsGrid")
        self.lineOutputDir = QLineEdit(self.groupPaths)
        self.lineOutputDir.setObjectName(u"lineOutputDir")
        self.lineOutputDir.setStyleSheet(u"")
        self.lineOutputDir.setReadOnly(True)

        self.pathsGrid.addWidget(self.lineOutputDir, 3, 1, 1, 1)

        self.lineModelPath = QLineEdit(self.groupPaths)
        self.lineModelPath.setObjectName(u"lineModelPath")
        self.lineModelPath.setMinimumSize(QSize(200, 0))
        self.lineModelPath.setStyleSheet(u"")
        self.lineModelPath.setReadOnly(True)

        self.pathsGrid.addWidget(self.lineModelPath, 1, 1, 1, 1)

        self.labelModelPath = QLabel(self.groupPaths)
        self.labelModelPath.setObjectName(u"labelModelPath")
        self.labelModelPath.setStyleSheet(u"")

        self.pathsGrid.addWidget(self.labelModelPath, 1, 0, 1, 1)

        self.labelOutDir = QLabel(self.groupPaths)
        self.labelOutDir.setObjectName(u"labelOutDir")
        self.labelOutDir.setStyleSheet(u"")

        self.pathsGrid.addWidget(self.labelOutDir, 3, 0, 1, 1)

        self.btnBrowseOutput = QPushButton(self.groupPaths)
        self.btnBrowseOutput.setObjectName(u"btnBrowseOutput")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.btnBrowseOutput.sizePolicy().hasHeightForWidth())
        self.btnBrowseOutput.setSizePolicy(sizePolicy3)
        self.btnBrowseOutput.setMinimumSize(QSize(32, 25))
        self.btnBrowseOutput.setMaximumSize(QSize(32, 25))
        self.btnBrowseOutput.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnBrowseOutput.setStyleSheet(u"")

        self.pathsGrid.addWidget(self.btnBrowseOutput, 3, 2, 1, 1)

        self.btnBrowseModel = QPushButton(self.groupPaths)
        self.btnBrowseModel.setObjectName(u"btnBrowseModel")
        self.btnBrowseModel.setMinimumSize(QSize(32, 25))
        self.btnBrowseModel.setMaximumSize(QSize(32, 25))
        self.btnBrowseModel.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnBrowseModel.setStyleSheet(u"")

        self.pathsGrid.addWidget(self.btnBrowseModel, 1, 2, 1, 1)


        self.verticalLayout_3.addWidget(self.groupPaths)

        self.groupBox = QGroupBox(self.widget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMinimumSize(QSize(0, 80))
        self.groupBox.setStyleSheet(u"QLabel:disabled {\n"
"    color:  #1c1c1c;   \n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    border: 1px solid #333;\n"
"    color:  #1c1c1c;   \n"
"}\n"
"\n"
"QLineEdit:disabled {\n"
"    border: 2px solid #333;\n"
"    color:  #1c1c1c;   \n"
"}")
        self.layoutWidget = QWidget(self.groupBox)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(10, 20, 411, 31))
        self.modeRadioLayout = QHBoxLayout(self.layoutWidget)
        self.modeRadioLayout.setObjectName(u"modeRadioLayout")
        self.modeRadioLayout.setContentsMargins(0, 0, 0, 0)
        self.checkBoxAuto = QCheckBox(self.layoutWidget)
        self.checkBoxAuto.setObjectName(u"checkBoxAuto")
        self.checkBoxAuto.setStyleSheet(u"QCheckBox::indicator {\n"
"    width: 14px;\n"
"    height: 14px;\n"
"    border: 1px solid white;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked:enabled {\n"
"	image: url(:/icons/icons/tick_icon.png);\n"
"}\n"
"\n"
"QCheckBox:disabled { \n"
"	border: 2px solid #333; color: #1c1c1c; \n"
"}\n"
"\n"
"QCheckBox::indicator:disabled {\n"
"    border: 1px solid  #1c1c1c; \n"
"}")

        self.modeRadioLayout.addWidget(self.checkBoxAuto)

        self.modeSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.modeRadioLayout.addItem(self.modeSpacer)

        self.labelBatch_3 = QLabel(self.layoutWidget)
        self.labelBatch_3.setObjectName(u"labelBatch_3")

        self.modeRadioLayout.addWidget(self.labelBatch_3)

        self.batch_size_sb = QSpinBox(self.layoutWidget)
        self.batch_size_sb.setObjectName(u"batch_size_sb")
        self.batch_size_sb.setStyleSheet(u"QSpinBox:disabled { \n"
" border: 2px solid #333; color: #1c1c1c; \n"
"}")
        self.batch_size_sb.setMinimum(1)
        self.batch_size_sb.setMaximum(1024)
        self.batch_size_sb.setValue(4)

        self.modeRadioLayout.addWidget(self.batch_size_sb)


        self.verticalLayout_3.addWidget(self.groupBox)

        self.deviceRow = QHBoxLayout()
        self.deviceRow.setObjectName(u"deviceRow")
        self.labelPrecision = QLabel(self.widget)
        self.labelPrecision.setObjectName(u"labelPrecision")
        self.labelPrecision.setStyleSheet(u"QLabel:disabled {\n"
"    color:  #1c1c1c;   \n"
"}\n"
"")

        self.deviceRow.addWidget(self.labelPrecision)

        self.comboPrecision = QComboBox(self.widget)
        self.comboPrecision.addItem("")
        self.comboPrecision.addItem("")
        self.comboPrecision.addItem("")
        self.comboPrecision.setObjectName(u"comboPrecision")
        self.comboPrecision.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.comboPrecision.setStyleSheet(u"QComboBox:disabled {\n"
"    border: 1px solid #333;\n"
"    color:  #1c1c1c;   \n"
"}\n"
"")

        self.deviceRow.addWidget(self.comboPrecision)

        self.deviceSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.deviceRow.addItem(self.deviceSpacer)


        self.verticalLayout_3.addLayout(self.deviceRow)

        self.groupInt8 = QGroupBox(self.widget)
        self.groupInt8.setObjectName(u"groupInt8")
        self.groupInt8.setEnabled(False)
        self.groupInt8.setMinimumSize(QSize(444, 0))
        self.groupInt8.setMaximumSize(QSize(500, 140))
        self.groupInt8.setStyleSheet(u"")
        self.groupInt8.setCheckable(False)
        self.int8Grid = QGridLayout(self.groupInt8)
        self.int8Grid.setObjectName(u"int8Grid")
        self.labelCalibFolder = QLabel(self.groupInt8)
        self.labelCalibFolder.setObjectName(u"labelCalibFolder")
        self.labelCalibFolder.setStyleSheet(u"QLabel:disabled {\n"
"    color:  #1c1c1c;   \n"
"}\n"
"")

        self.int8Grid.addWidget(self.labelCalibFolder, 0, 0, 1, 1)

        self.btnBrowseCalib = QPushButton(self.groupInt8)
        self.btnBrowseCalib.setObjectName(u"btnBrowseCalib")
        self.btnBrowseCalib.setEnabled(False)
        self.btnBrowseCalib.setMinimumSize(QSize(32, 25))
        self.btnBrowseCalib.setMaximumSize(QSize(32, 25))
        self.btnBrowseCalib.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnBrowseCalib.setStyleSheet(u"\n"
"QPushButton:disabled {\n"
"    border: 1px solid #333;\n"
"    color:  #1c1c1c;   \n"
"}\n"
"")

        self.int8Grid.addWidget(self.btnBrowseCalib, 0, 2, 1, 1)

        self.lineCalibFolder = QLineEdit(self.groupInt8)
        self.lineCalibFolder.setObjectName(u"lineCalibFolder")
        self.lineCalibFolder.setStyleSheet(u"QLineEdit:disabled {\n"
"    border: 2px solid #333;\n"
"    color:  #1c1c1c;   \n"
"}")
        self.lineCalibFolder.setReadOnly(True)

        self.int8Grid.addWidget(self.lineCalibFolder, 0, 1, 1, 1)


        self.verticalLayout_3.addWidget(self.groupInt8)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_5)

        self.StartExporting_btn = QPushButton(self.widget)
        self.StartExporting_btn.setObjectName(u"StartExporting_btn")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.StartExporting_btn.sizePolicy().hasHeightForWidth())
        self.StartExporting_btn.setSizePolicy(sizePolicy4)
        self.StartExporting_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_2.addWidget(self.StartExporting_btn)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_8.addItem(self.horizontalSpacer_7)

        self.StopExporting_btn = QPushButton(self.widget)
        self.StopExporting_btn.setObjectName(u"StopExporting_btn")
        self.StopExporting_btn.setMinimumSize(QSize(119, 0))
        self.StopExporting_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_8.addWidget(self.StopExporting_btn)


        self.verticalLayout_3.addLayout(self.horizontalLayout_8)

        self.line = QFrame(self.widget)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_3.addWidget(self.line)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_3 = QLabel(self.widget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(130, 0))
        self.label_3.setStyleSheet(u"font: 14pt \"Ubuntu\";")

        self.horizontalLayout_6.addWidget(self.label_3)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_9)

        self.btnRefreshEngine = QPushButton(self.widget)
        self.btnRefreshEngine.setObjectName(u"btnRefreshEngine")
        self.btnRefreshEngine.setMinimumSize(QSize(22, 22))
        self.btnRefreshEngine.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnRefreshEngine.setStyleSheet(u"QPushButton {\n"
"	background-color: rgb(238, 238, 236);\n"
"    border-radius: 11px; \n"
"}\n"
"")
        icon4 = QIcon()
        icon4.addFile(u":/icons/icons/refresh-cw-alt-svgrepo-com.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnRefreshEngine.setIcon(icon4)

        self.horizontalLayout_6.addWidget(self.btnRefreshEngine)


        self.verticalLayout_3.addLayout(self.horizontalLayout_6)

        self.tbEngineModels = QTableWidget(self.widget)
        if (self.tbEngineModels.columnCount() < 6):
            self.tbEngineModels.setColumnCount(6)
        self.tbEngineModels.setObjectName(u"tbEngineModels")
        self.tbEngineModels.setColumnCount(6)
        self.tbEngineModels.horizontalHeader().setCascadingSectionResizes(True)
        self.tbEngineModels.horizontalHeader().setMinimumSectionSize(110)
        self.tbEngineModels.horizontalHeader().setDefaultSectionSize(120)
        self.tbEngineModels.verticalHeader().setCascadingSectionResizes(True)
        self.tbEngineModels.verticalHeader().setDefaultSectionSize(40)

        self.verticalLayout_3.addWidget(self.tbEngineModels)


        self.verticalLayout_2.addWidget(self.widget)

        self.tabPanel.addTab(self.tabExport, "")

        self.horizontalLayout.addWidget(self.tabPanel)

        self.gbConsole = QGroupBox(self.centralwidget)
        self.gbConsole.setObjectName(u"gbConsole")
        self.gbConsole.setMinimumSize(QSize(600, 510))
        self.gbConsole.setStyleSheet(u"font-size: 22px;\n"
"color: #FFFFFF;\n"
"background-color: rgb(47, 51, 84);\n"
"")
        self.consoleLayout = QVBoxLayout(self.gbConsole)
        self.consoleLayout.setObjectName(u"consoleLayout")
        self.pteLogs = QTextEdit(self.gbConsole)
        self.pteLogs.setObjectName(u"pteLogs")
        self.pteLogs.setStyleSheet(u"QTextEdit#pteLogs {\n"
"    background-color: #0A1022;      \n"
"    border: 1px solid #2A3553;       \n"
"    color: #CFE3FF;                 \n"
"    font-family: \"JetBrains Mono\", \"Cascadia Code\", monospace; \n"
"    font-size: 12px;               \n"
"    padding: 4px;                 \n"
"    border-radius: 6px;              \n"
"}\n"
"\n"
"\n"
"")
        self.pteLogs.setReadOnly(True)

        self.consoleLayout.addWidget(self.pteLogs)


        self.horizontalLayout.addWidget(self.gbConsole)


        self.verticalLayout.addLayout(self.horizontalLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1100, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabPanel.setCurrentIndex(5)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"YOLO Fine-Tuning Studio", None))
        self.help_btn.setText("")
        self.minimize_btn.setText("")
        self.maximize_btn.setText("")
        self.close_btn.setText("")
        self.autoRunninglb.setText("")
        self.btnRunAuto.setText(QCoreApplication.translate("MainWindow", u"Run Auto", None))
        self.btnStopAuto.setText(QCoreApplication.translate("MainWindow", u"Stop Auto", None))
        self.lblTrainScratch.setText(QCoreApplication.translate("MainWindow", u"Train from scratch", None))
        self.rbyolon.setText(QCoreApplication.translate("MainWindow", u"YOLOv8n", None))
        self.rbyolol.setText(QCoreApplication.translate("MainWindow", u"YOLOv8l", None))
        self.rbyolos.setText(QCoreApplication.translate("MainWindow", u"YOLOv8s", None))
        self.rbyolox.setText(QCoreApplication.translate("MainWindow", u"YOLOv8x", None))
        self.rbyolom.setText(QCoreApplication.translate("MainWindow", u"YOLOv8m", None))
        self.cbTrainFromScratch.setText("")
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"Pretrained", None))
        self.lePretrainedPath.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g. yolov8n.pt", None))
        self.btnBrowsePretrained.setText(QCoreApplication.translate("MainWindow", u"\u2026", None))
        self.gbFT.setTitle(QCoreApplication.translate("MainWindow", u"Fine-Tuning Strategy", None))
        self.rbFeatureExtraction.setText(QCoreApplication.translate("MainWindow", u"Feature Extraction", None))
        self.rbFullFT.setText(QCoreApplication.translate("MainWindow", u"Full Fine-Tuning", None))
        self.rbLayerWise.setText(QCoreApplication.translate("MainWindow", u"Layer-wise FT", None))
        self.tabPanel.setTabText(self.tabPanel.indexOf(self.tabModel), QCoreApplication.translate("MainWindow", u"Model", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"Dataset Path", None))
        self.leDatasetPath.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Select dataset root\u2026", None))
        self.btnBrowseDataset.setText(QCoreApplication.translate("MainWindow", u"\u2026", None))
        self.tabPanel.setTabText(self.tabPanel.indexOf(self.tabDataset), QCoreApplication.translate("MainWindow", u"Dataset", None))
        self.lblYamlPath.setText(QCoreApplication.translate("MainWindow", u"YAML File", None))
        self.leYamlPath.setPlaceholderText(QCoreApplication.translate("MainWindow", u"dataset.yaml", None))
        self.btnBrowseYaml.setText(QCoreApplication.translate("MainWindow", u"\u2026", None))
        self.lblNc.setText(QCoreApplication.translate("MainWindow", u"nc", None))
        self.lblClasses.setText(QCoreApplication.translate("MainWindow", u"Classes", None))
        self.leNewClass.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Insert class name", None))
        self.btnAddClass.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.btnRemoveClass.setText(QCoreApplication.translate("MainWindow", u"Remove", None))
        self.btnGenerateYaml.setText(QCoreApplication.translate("MainWindow", u"Generate YAML", None))
        self.tabPanel.setTabText(self.tabPanel.indexOf(self.tabYaml), QCoreApplication.translate("MainWindow", u"YAML", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Train:", None))
        self.teCommandPreview.setPlaceholderText(QCoreApplication.translate("MainWindow", u"yolo train...", None))
        self.lblCmdPreview.setText(QCoreApplication.translate("MainWindow", u"Command preview", None))
        self.btnAdjustHparams.setText(QCoreApplication.translate("MainWindow", u"Adjust Hyperparameters", None))
        self.lb_start_traianing.setText("")
        self.btnStartTraining.setText(QCoreApplication.translate("MainWindow", u"Start Training \u25b6", None))
        self.btnStopTraining.setText(QCoreApplication.translate("MainWindow", u"Stop Training", None))
        self.btnOpenLogFolder.setText(QCoreApplication.translate("MainWindow", u"Open Logs Folder", None))
        self.lbLog.setText("")
        self.tabPanel.setTabText(self.tabPanel.indexOf(self.tabTrain), QCoreApplication.translate("MainWindow", u"Train", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Trained Models:", None))
        self.textEdit.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Ubuntu'; font-size:16px; font-weight:400; font-style:normal;\" bgcolor=\"#1e1e1e\">\n"
"<h3 style=\" margin-top:14px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:large; font-weight:700; color:#a0c4ff;\">Trained Models List</span></h3>\n"
"<p style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" color:#dcdcdc;\">This section contains detailed information about each training session.</span></p>\n"
"<h4 style=\" margin-top:12px; margin-b"
                        "ottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:medium; font-weight:700; color:#89c2d9;\">Features:</span></h4>\n"
"<ol style=\"margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; -qt-list-indent: 1;\">\n"
"<li style=\" color:#dcdcdc;\" style=\" margin-top:12px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-weight:700; color:#ffffff;\">Double-click on a record:</span></li>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:2; text-indent:0px;\"><span style=\" font-weight:700; color:#d0d0d0;\">Displays the full record information vertically.</span></p>\n"
"<li style=\" color:#dcdcdc;\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-weight:700; color:#ffffff;\">Right-click on a record:</span></li></ol>\n"
"<p style=\" marg"
                        "in-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:2; text-indent:0px;\"><span style=\" font-weight:700; color:#d0d0d0;\">Opens a context menu with three options:</span></p>\n"
"<ul style=\"margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; -qt-list-indent: 3;\">\n"
"<li style=\" font-weight:700; color:#ffffff;\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Delete model file \u2192 Deletes the weight file</li>\n"
"<li style=\" font-weight:700; color:#ffffff;\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">View logs \u2192 Opens the runs folder</li>\n"
"<li style=\" font-weight:700; color:#ffffff;\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Reveal in folder \u2192 Shows the folder containing the weight file</li></ul></body></html>", None))
        self.tabPanel.setTabText(self.tabPanel.indexOf(self.result_tab), QCoreApplication.translate("MainWindow", u"Results", None))
        self.groupPaths.setTitle(QCoreApplication.translate("MainWindow", u"Paths", None))
        self.lineOutputDir.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g. runs/exported_engines", None))
        self.lineModelPath.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g. runs/train/exp/weights/best.pt", None))
        self.labelModelPath.setText(QCoreApplication.translate("MainWindow", u"[ Model Path ]:", None))
        self.labelOutDir.setText(QCoreApplication.translate("MainWindow", u"[ Output Directory ]:", None))
        self.btnBrowseOutput.setText(QCoreApplication.translate("MainWindow", u"\u2026", None))
        self.btnBrowseModel.setText(QCoreApplication.translate("MainWindow", u"\u2026", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Mode", None))
        self.checkBoxAuto.setText(QCoreApplication.translate("MainWindow", u"Dynamic", None))
        self.labelBatch_3.setText(QCoreApplication.translate("MainWindow", u"Batch Size:", None))
        self.labelPrecision.setText(QCoreApplication.translate("MainWindow", u"Precision:", None))
        self.comboPrecision.setItemText(0, QCoreApplication.translate("MainWindow", u"FP32", None))
        self.comboPrecision.setItemText(1, QCoreApplication.translate("MainWindow", u"FP16", None))
        self.comboPrecision.setItemText(2, QCoreApplication.translate("MainWindow", u"INT8", None))

        self.groupInt8.setTitle(QCoreApplication.translate("MainWindow", u"INT8 Calibration ", None))
        self.labelCalibFolder.setText(QCoreApplication.translate("MainWindow", u"Calibration Data Folder:", None))
        self.btnBrowseCalib.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.lineCalibFolder.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Select a folder with representative .jpg/.png images", None))
        self.StartExporting_btn.setText(QCoreApplication.translate("MainWindow", u"Start Exporting", None))
        self.StopExporting_btn.setText(QCoreApplication.translate("MainWindow", u"Stop Exporting", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Engine Models", None))
        self.btnRefreshEngine.setText("")
        self.tabPanel.setTabText(self.tabPanel.indexOf(self.tabExport), QCoreApplication.translate("MainWindow", u"Export", None))
        self.gbConsole.setTitle(QCoreApplication.translate("MainWindow", u"Training Terminal", None))
        self.pteLogs.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Logs will appear here\u2026", None))
    # retranslateUi

