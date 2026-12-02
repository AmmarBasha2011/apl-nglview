"""مولّد تلقائياً — مكتبة nglview لـ APL.

عرض الجزيئات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nglview، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NGLVIEW_FUNCS = {
    "إن_جي_إل_فيو_أساس_أساس_ويدجيت": "nglview.base.BaseWidget",
    "إن_جي_إل_فيو_أساس_ادابتور_تراجيكتوري": "nglview.base_adaptor.Trajectory",
    "إن_جي_إل_فيو_أساس_ادابتور_تراجيكتوري_جلب_كورديناتيس": "nglview.base_adaptor.Trajectory.get_coordinates",
    "إن_جي_إل_فيو_أساس_ادابتور_ستروكتور": "nglview.base_adaptor.Structure",
    "إن_جي_إل_فيو_أساس_ادابتور_ستروكتور_جلب_ستروكتور_نص": "nglview.base_adaptor.Structure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_ASE_تراجيكتوري": "nglview.adaptor.ASETrajectory",
    "إن_جي_إل_فيو_ادابتور_ASE_تراجيكتوري_جلب_ستروكتور_نص": "nglview.adaptor.ASETrajectory.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_ASE_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.ASETrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_ASE_ستروكتور": "nglview.adaptor.ASEStructure",
    "إن_جي_إل_فيو_ادابتور_ASE_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.ASEStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_HTMD_تراجيكتوري": "nglview.adaptor.HTMDTrajectory",
    "إن_جي_إل_فيو_ادابتور_HTMD_تراجيكتوري_جلب_ستروكتور_نص": "nglview.adaptor.HTMDTrajectory.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_HTMD_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.HTMDTrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_IOTBX_ستروكتور": "nglview.adaptor.IOTBXStructure",
    "إن_جي_إل_فيو_ادابتور_IOTBX_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.IOTBXStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_IO_بيانات_ستروكتور": "nglview.adaptor.IODataStructure",
    "إن_جي_إل_فيو_ادابتور_IO_بيانات_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.IODataStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_MD_اناليسيس_تراجيكتوري": "nglview.adaptor.MDAnalysisTrajectory",
    "إن_جي_إل_فيو_ادابتور_MD_اناليسيس_تراجيكتوري_جلب_ستروكتور_نص": "nglview.adaptor.MDAnalysisTrajectory.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_MD_اناليسيس_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.MDAnalysisTrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_MD_تراج_تراجيكتوري": "nglview.adaptor.MDTrajTrajectory",
    "إن_جي_إل_فيو_ادابتور_MD_تراج_تراجيكتوري_جلب_ستروكتور_نص": "nglview.adaptor.MDTrajTrajectory.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_MD_تراج_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.MDTrajTrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_QC_يليمينتال_ستروكتور": "nglview.adaptor.QCElementalStructure",
    "إن_جي_إل_فيو_ادابتور_QC_يليمينتال_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.QCElementalStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_بارم_يد_تراجيكتوري": "nglview.adaptor.ParmEdTrajectory",
    "إن_جي_إل_فيو_ادابتور_بارم_يد_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.ParmEdTrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_بارم_يد_ستروكتور": "nglview.adaptor.ParmEdStructure",
    "إن_جي_إل_فيو_ادابتور_بارم_يد_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.ParmEdStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_بدب_يد_ستروكتور": "nglview.adaptor.PdbIdStructure",
    "إن_جي_إل_فيو_ادابتور_بدب_يد_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.PdbIdStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_برودي_تراجيكتوري": "nglview.adaptor.ProdyTrajectory",
    "إن_جي_إل_فيو_ادابتور_برودي_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.ProdyTrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_برودي_ستروكتور": "nglview.adaptor.ProdyStructure",
    "إن_جي_إل_فيو_ادابتور_برودي_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.ProdyStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_بسي_4_ستروكتور": "nglview.adaptor.Psi4Structure",
    "إن_جي_إل_فيو_ادابتور_بي_تراج_تراجيكتوري": "nglview.adaptor.PyTrajTrajectory",
    "إن_جي_إل_فيو_ادابتور_بي_تراج_تراجيكتوري_جلب_ستروكتور_نص": "nglview.adaptor.PyTrajTrajectory.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_بي_تراج_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.PyTrajTrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_بيوبيثون_ستروكتور": "nglview.adaptor.BiopythonStructure",
    "إن_جي_إل_فيو_ادابتور_بيوبيثون_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.BiopythonStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_ردكيت_ستروكتور": "nglview.adaptor.RdkitStructure",
    "إن_جي_إل_فيو_ادابتور_ردكيت_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.RdkitStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_روسيتا_ستروكتور": "nglview.adaptor.RosettaStructure",
    "إن_جي_إل_فيو_ادابتور_روسيتا_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.RosettaStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_ريجيستير_باكيند": "nglview.adaptor.register_backend",
    "إن_جي_إل_فيو_ادابتور_ستشرودينجير_تراجيكتوري": "nglview.adaptor.SchrodingerTrajectory",
    "إن_جي_إل_فيو_ادابتور_ستشرودينجير_تراجيكتوري_جلب_ستروكتور_نص": "nglview.adaptor.SchrodingerTrajectory.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_ستشرودينجير_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.SchrodingerTrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_ستشرودينجير_تراجيكتوري_فروم_فيليس": "nglview.adaptor.SchrodingerTrajectory.from_files",
    "إن_جي_إل_فيو_ادابتور_ستشرودينجير_ستروكتور": "nglview.adaptor.SchrodingerStructure",
    "إن_جي_إل_فيو_ادابتور_ستشرودينجير_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.SchrodingerStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_سيمبليتراج_تراجيكتوري": "nglview.adaptor.SimpletrajTrajectory",
    "إن_جي_إل_فيو_ادابتور_سيمبليتراج_تراجيكتوري_جلب_ستروكتور_نص": "nglview.adaptor.SimpletrajTrajectory.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_سيمبليتراج_تراجيكتوري_جلب_كورديناتيس": "nglview.adaptor.SimpletrajTrajectory.get_coordinates",
    "إن_جي_إل_فيو_ادابتور_مكستيمب_غلاف": "nglview.adaptor.mkstemp_wrapper",
    "إن_جي_إل_فيو_ادابتور_ملف_ستروكتور": "nglview.adaptor.FileStructure",
    "إن_جي_إل_فيو_ادابتور_ملف_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.FileStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_نص_ستروكتور": "nglview.adaptor.TextStructure",
    "إن_جي_إل_فيو_ادابتور_نص_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.TextStructure.get_structure_string",
    "إن_جي_إل_فيو_ادابتور_وبينبابيل_ستروكتور": "nglview.adaptor.OpenbabelStructure",
    "إن_جي_إل_فيو_ادابتور_وبينبابيل_ستروكتور_جلب_ستروكتور_نص": "nglview.adaptor.OpenbabelStructure.get_structure_string",
    "إن_جي_إل_فيو_بيانات_ساورك_داتاساورك_ريجيستري": "nglview.data_source.DatasourceRegistry",
    "إن_جي_إل_فيو_بيانات_ساورك_داتاساورك_ريجيستري_أضف": "nglview.data_source.DatasourceRegistry.add",
    "إن_جي_إل_فيو_ريبريسينتاتيون_ريبريسينتاتيون_كونترول": "nglview.representation.RepresentationControl",
    "إن_جي_إل_فيو_ريموت_ثريد_ريموت_استدعاء_ثريد": "nglview.remote_thread.RemoteCallThread",
    "إن_جي_إل_فيو_ريموت_ثريد_ريموت_استدعاء_ثريد_شغّل": "nglview.remote_thread.RemoteCallThread.run",
    "إن_جي_إل_فيو_ساندبوكس_أساس_أساس_MD": "nglview.sandbox.base.BaseMD",
    "إن_جي_إل_فيو_ساندبوكس_أساس_أساس_MD_إيقاف": "nglview.sandbox.base.BaseMD.stop",
    "إن_جي_إل_فيو_ساندبوكس_أساس_أساس_MD_حدّث": "nglview.sandbox.base.BaseMD.update",
    "إن_جي_إل_فيو_ساندبوكس_أساس_أساس_MD_ينيتياليز": "nglview.sandbox.base.BaseMD.initialize",
    "إن_جي_إل_فيو_ساندبوكس_جريد_عرض_جريد_بوكس_NGL": "nglview.sandbox.grid_view.GridBoxNGL",
    "إن_جي_إل_فيو_ساندبوكس_جريد_عرض_جريد_بوكس_NGL_أضف_كلاس": "nglview.sandbox.grid_view.GridBoxNGL.add_class",
    "إن_جي_إل_فيو_ساندبوكس_جريد_عرض_جريد_بوكس_NGL_فولسكرين": "nglview.sandbox.grid_view.GridBoxNGL.fullscreen",
    "إن_جي_إل_فيو_ساندبوكس_جريد_عرض_جريد_بوكس_عرض_اند_بلير": "nglview.sandbox.grid_view.GridBoxViewAndPlayer",
    "إن_جي_إل_فيو_ساندبوكس_جريد_عرض_جريد_عرض": "nglview.sandbox.grid_view.grid_view",
    "إن_جي_إل_فيو_ساندبوكس_جريد_عرض_فولسكرين_نمط": "nglview.sandbox.grid_view.fullscreen_mode",
    "إن_جي_إل_فيو_ساندبوكس_لاب_لاب_ديسبلي": "nglview.sandbox.lab.lab_display",
    "إن_جي_إل_فيو_ساندبوكس_ينتيربولات_سموث": "nglview.sandbox.interpolate.smooth",
    "إن_جي_إل_فيو_ستاج_ستاج": "nglview.stage.Stage",
    "إن_جي_إل_فيو_ستاج_ستاج_ضبط_باراميتيرس": "nglview.stage.Stage.set_parameters",
    "إن_جي_إل_فيو_شاب_شاب": "nglview.shape.Shape",
    "إن_جي_إل_فيو_شاب_شاب_أضف": "nglview.shape.Shape.add",
    "إن_جي_إل_فيو_شاب_شاب_أضف_بوفير": "nglview.shape.Shape.add_buffer",
    "إن_جي_إل_فيو_شو_ديمو": "nglview.show.demo",
    "إن_جي_إل_فيو_شو_شو_اس": "nglview.show.show_ase",
    "إن_جي_إل_فيو_شو_شو_اسيتراج": "nglview.show.show_asetraj",
    "إن_جي_إل_فيو_شو_شو_بارميد": "nglview.show.show_parmed",
    "إن_جي_إل_فيو_شو_شو_بدبيد": "nglview.show.show_pdbid",
    "إن_جي_إل_فيو_شو_شو_برودي": "nglview.show.show_prody",
    "إن_جي_إل_فيو_شو_شو_بسي_4": "nglview.show.show_psi4",
    "إن_جي_إل_فيو_شو_شو_بيتراج": "nglview.show.show_pytraj",
    "إن_جي_إل_فيو_شو_شو_بيماتجين": "nglview.show.show_pymatgen",
    "إن_جي_إل_فيو_شو_شو_بيوبيثون": "nglview.show.show_biopython",
    "إن_جي_إل_فيو_شو_شو_ردكيت": "nglview.show.show_rdkit",
    "إن_جي_إل_فيو_شو_شو_روسيتا": "nglview.show.show_rosetta",
    "إن_جي_إل_فيو_شو_شو_ستروكتور_ملف": "nglview.show.show_structure_file",
    "إن_جي_إل_فيو_شو_شو_ستشرودينجير": "nglview.show.show_schrodinger",
    "إن_جي_إل_فيو_شو_شو_سيمبليتراج": "nglview.show.show_simpletraj",
    "إن_جي_إل_فيو_شو_شو_قسيليمينتال": "nglview.show.show_qcelemental",
    "إن_جي_إل_فيو_شو_شو_مداناليسيس": "nglview.show.show_mdanalysis",
    "إن_جي_إل_فيو_شو_شو_مدتراج": "nglview.show.show_mdtraj",
    "إن_جي_إل_فيو_شو_شو_ملف": "nglview.show.show_file",
    "إن_جي_إل_فيو_شو_شو_نص": "nglview.show.show_text",
    "إن_جي_إل_فيو_شو_شو_هتمد": "nglview.show.show_htmd",
    "إن_جي_إل_فيو_شو_شو_وبينبابيل": "nglview.show.show_openbabel",
    "إن_جي_إل_فيو_شو_شو_ورل": "nglview.show.show_url",
    "إن_جي_إل_فيو_شو_شو_يوتبكس": "nglview.show.show_iotbx",
    "إن_جي_إل_فيو_شو_شو_يوداتا": "nglview.show.show_iodata",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول": "nglview.viewer_control.ViewerControl",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول_ابلي_ماتريكس": "nglview.viewer_control.ViewerControl.apply_matrix",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول_اليجن": "nglview.viewer_control.ViewerControl.align",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول_ترانسلات": "nglview.viewer_control.ViewerControl.translate",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول_دوّر": "nglview.viewer_control.ViewerControl.rotate",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول_زوم": "nglview.viewer_control.ViewerControl.zoom",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول_سبين": "nglview.viewer_control.ViewerControl.spin",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول_سينتير": "nglview.viewer_control.ViewerControl.center",
    "إن_جي_إل_فيو_فيوير_كونترول_فيوير_كونترول_ورينت": "nglview.viewer_control.ViewerControl.orient",
    "إن_جي_إل_فيو_كومبونينت_كومبونينت_فيوير": "nglview.component.ComponentViewer",
    "إن_جي_إل_فيو_كومبونينت_كومبونينت_فيوير_أضف_ريبريسينتاتيون": "nglview.component.ComponentViewer.add_representation",
    "إن_جي_إل_فيو_كومبونينت_كومبونينت_فيوير_شو": "nglview.component.ComponentViewer.show",
    "إن_جي_إل_فيو_كومبونينت_كومبونينت_فيوير_ضبط_بوسيتيون": "nglview.component.ComponentViewer.set_position",
    "إن_جي_إل_فيو_كومبونينت_كومبونينت_فيوير_ضبط_روتاتيون": "nglview.component.ComponentViewer.set_rotation",
    "إن_جي_إل_فيو_كومبونينت_كومبونينت_فيوير_ضبط_سكال": "nglview.component.ComponentViewer.set_scale",
    "إن_جي_إل_فيو_كومبونينت_كومبونينت_فيوير_ضبط_كورديناتيس": "nglview.component.ComponentViewer.set_coordinates",
    "إن_جي_إل_فيو_كومبونينت_كومبونينت_فيوير_هيد": "nglview.component.ComponentViewer.hide",
    "إن_جي_إل_فيو_كونتريب_موفي_موفي_ماكير": "nglview.contrib.movie.MovieMaker",
    "إن_جي_إل_فيو_كونتريب_موفي_موفي_ماكير_ماك": "nglview.contrib.movie.MovieMaker.make",
    "إن_جي_إل_فيو_كونتريب_موفي_موفي_ماكير_ماك_ولد_يمبل": "nglview.contrib.movie.MovieMaker.make_old_impl",
    "إن_جي_إل_فيو_كونتريب_موفي_موفي_ماكير_نوم": "nglview.contrib.movie.MovieMaker.sleep",
    "إن_جي_إل_فيو_كونتريب_موفي_موفي_ماكير_ينتيروبت": "nglview.contrib.movie.MovieMaker.interupt",
    "إن_جي_إل_فيو_لياوت_ماك_فورم_عنصر_لياوت": "nglview.layout.make_form_item_layout",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_تسلسل_إلى_نص": "nglview.utils.py_utils.seq_to_string",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_تيمبفولدير": "nglview.utils.py_utils.tempfolder",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_جلب_اسم": "nglview.utils.py_utils.get_name",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_جلب_بوسيتيف_فهرس": "nglview.utils.py_utils.get_positive_index",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_جلب_ريبر_ناميس_فروم_قاموس": "nglview.utils.py_utils.get_repr_names_from_dict",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_جلب_كولورس_فروم_ب_64": "nglview.utils.py_utils.get_colors_from_b64",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_ديسبلي_جيف": "nglview.utils.py_utils.display_gif",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_ديكود_أساس_64": "nglview.utils.py_utils.decode_base64",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_سناكيفي": "nglview.utils.py_utils.snakify",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_سوبميت": "nglview.utils.py_utils.submit",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_كليك": "nglview.utils.py_utils.click",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_ملف_ماناجير": "nglview.utils.py_utils.FileManager",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_ملف_ماناجير_اقرأ": "nglview.utils.py_utils.FileManager.read",
    "إن_جي_إل_فيو_وتيلس_بي_وتيلس_ينكود_أساس_64": "nglview.utils.py_utils.encode_base64",
    "إن_جي_إل_فيو_وتيلس_تيست_وتيلس_جلب_موكيد_تراج": "nglview.utils.test_utils.get_mocked_traj",
    "إن_جي_إل_فيو_وتيلس_جس_وتيلس_شغّل": "nglview.utils.js_utils.run",
    "إن_جي_إل_فيو_وتيلس_جس_وتيلس_شو_تولبار": "nglview.utils.js_utils.show_toolbar",
    "إن_جي_إل_فيو_وتيلس_جس_وتيلس_نجل_ديمو": "nglview.utils.js_utils.ngl_demo",
    "إن_جي_إل_فيو_وتيلس_جس_وتيلس_هيد_تولبار": "nglview.utils.js_utils.hide_toolbar",
    "إن_جي_إل_فيو_وتيلس_جس_وتيلس_يكسيكوت": "nglview.utils.js_utils.execute",
    "إن_جي_إل_فيو_وتيلس_جس_وتيلس_ينيت_فونكس": "nglview.utils.js_utils.init_funcs",
    "إن_جي_إل_فيو_وتيلس_ويدجيت_وتيلس_انتظار": "nglview.utils.widget_utils.wait",
    "إن_جي_إل_فيو_وتيلس_ويدجيت_وتيلس_جلب_ويدجيت_حسب_اسم": "nglview.utils.widget_utils.get_widget_by_name",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت": "nglview.widget.NGLWidget",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_أضف_بدبيد": "nglview.widget.NGLWidget.add_pdbid",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_أضف_تراجيكتوري": "nglview.widget.NGLWidget.add_trajectory",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_أضف_ريبريسينتاتيون": "nglview.widget.NGLWidget.add_representation",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_أضف_ستروكتور": "nglview.widget.NGLWidget.add_structure",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_أضف_كومبونينت": "nglview.widget.NGLWidget.add_component",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_احذف_كومبونينت": "nglview.widget.NGLWidget.remove_component",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_امسح": "nglview.widget.NGLWidget.clear",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_امسح_ريبريسينتاتيونس": "nglview.widget.NGLWidget.clear_representations",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_حدّث_ريبريسينتاتيون": "nglview.widget.NGLWidget.update_representation",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_دونلود_يماج": "nglview.widget.NGLWidget.download_image",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_ديسبلي": "nglview.widget.NGLWidget.display",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_ريندير_يماج": "nglview.widget.NGLWidget.render_image",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_سينتير": "nglview.widget.NGLWidget.center",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_سينتير_عرض": "nglview.widget.NGLWidget.center_view",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_شو": "nglview.widget.NGLWidget.show",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_شو_فقط": "nglview.widget.NGLWidget.show_only",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_ضبط_ريبريسينتاتيونس": "nglview.widget.NGLWidget.set_representations",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_كولور_حسب": "nglview.widget.NGLWidget.color_by",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_هاندل_ريسيز": "nglview.widget.NGLWidget.handle_resize",
    "إن_جي_إل_فيو_ويدجيت_NGL_ويدجيت_هيد": "nglview.widget.NGLWidget.hide",
    "إن_جي_إل_فيو_ويدجيت_أساس_ويدجيت_أساس": "nglview.widget_base.WidgetBase",
    "إن_جي_إل_فيو_ويدجيت_أساس_ويدجيت_أساس_ريندير_يماج": "nglview.widget_base.WidgetBase.render_image",
    "إن_جي_إل_فيو_ويدجيت_أساس_ويدجيت_أساس_ضبط_كورديناتيس": "nglview.widget_base.WidgetBase.set_coordinates",
    "إن_جي_إل_فيو_ويدجيت_أساس_ويدجيت_أساس_عند_لوديد": "nglview.widget_base.WidgetBase.on_loaded",
    "إن_جي_إل_فيو_ويدجيت_أساس_ويدجيت_أساس_هاندل_ريسيز": "nglview.widget_base.WidgetBase.handle_resize",
    "إن_جي_إل_فيو_ويدجيت_اكتب_هتمل": "nglview.widget.write_html",
    "إن_جي_إل_فيو_ويدجيت_فولسكرين": "nglview.widget.Fullscreen",
    "إن_جي_إل_فيو_ويدجيت_فولسكرين_فولسكرين": "nglview.widget.Fullscreen.fullscreen",
    "إن_جي_إل_فيو_ويدجيت_فولسكرين_هاندل_ريسيز": "nglview.widget.Fullscreen.handle_resize",
    "إن_جي_إل_فيو_ويدجيت_مولستار_مولستار_عرض": "nglview.widget_molstar.MolstarView",
    "إن_جي_إل_فيو_ويدجيت_مولستار_مولستار_عرض_أضف_تراجيكتوري": "nglview.widget_molstar.MolstarView.add_trajectory",
    "إن_جي_إل_فيو_ويدجيت_مولستار_مولستار_عرض_أضف_ريبريسينتاتيون": "nglview.widget_molstar.MolstarView.add_representation",
    "إن_جي_إل_فيو_ويدجيت_مولستار_مولستار_عرض_أضف_ستروكتور": "nglview.widget_molstar.MolstarView.add_structure",
    "إن_جي_إل_فيو_ويدجيت_مولستار_مولستار_عرض_أضف_كومبونينت": "nglview.widget_molstar.MolstarView.add_component",
    "إن_جي_إل_فيو_ويدجيت_مولستار_مولستار_عرض_حمّل_سبيك": "nglview.widget_molstar.MolstarView.load_spec",
    "إن_جي_إل_فيو_ينتيربولات_ليرب": "nglview.interpolate.lerp",
    "إن_جي_إل_فيو_ينتيربولات_لينير": "nglview.interpolate.linear",
}

NGLVIEW_CONSTS = {
    "إن_جي_إل_فيو_افتراضي_NGL_BASE_URL": "nglview.default.NGL_BASE_URL",
    "إن_جي_إل_فيو_افتراضي_افتراضي_TEXT_WIDTH": "nglview.default.DEFAULT_TEXT_WIDTH",
    "إن_جي_إل_فيو_افتراضي_افتراضي_بادينج": "nglview.default.DEFAULT_PADDING",
    "إن_جي_إل_فيو_افتراضي_افتراضي_سليدير_WIDTH": "nglview.default.DEFAULT_SLIDER_WIDTH",
    "إن_جي_إل_فيو_افتراضي_دروبدون_MAX_WIDTH": "nglview.default.DROPDOWN_MAX_WIDTH",
    "إن_جي_إل_فيو_داتافيليس_ALA3": "nglview.datafiles.ALA3",
    "إن_جي_إل_فيو_داتافيليس_GRO": "nglview.datafiles.GRO",
    "إن_جي_إل_فيو_داتافيليس_PDB": "nglview.datafiles.PDB",
    "إن_جي_إل_فيو_داتافيليس_TRR": "nglview.datafiles.TRR",
    "إن_جي_إل_فيو_داتافيليس_XTC": "nglview.datafiles.XTC",
    "إن_جي_إل_فيو_داتافيليس_مودول_DIR": "nglview.datafiles.MODULE_DIR",
}

IMPORT_MODULES = ['nglview', 'nglview.adaptor', 'nglview.base', 'nglview.base_adaptor', 'nglview.component', 'nglview.contrib.movie', 'nglview.data_source', 'nglview.datafiles', 'nglview.default', 'nglview.interpolate', 'nglview.layout', 'nglview.remote_thread', 'nglview.representation', 'nglview.sandbox.base', 'nglview.sandbox.grid_view', 'nglview.sandbox.interpolate', 'nglview.sandbox.lab', 'nglview.shape', 'nglview.show', 'nglview.stage', 'nglview.utils.js_utils', 'nglview.utils.py_utils', 'nglview.utils.test_utils', 'nglview.utils.widget_utils', 'nglview.viewer_control', 'nglview.widget', 'nglview.widget_base', 'nglview.widget_molstar']
IMPORT_CHECK = r"(?<![\w.])(?:nglview)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NGLVIEW_HELP = [
    "# nglview - عرض الجزيئات",
]

_NGLVIEW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nglview_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NGLVIEW_CONSTS:
        return NGLVIEW_CONSTS[word]
    if word in NGLVIEW_FUNCS:
        return NGLVIEW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NGLVIEW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NGLVIEW_TOKEN.sub(_nglview_replace, text)
