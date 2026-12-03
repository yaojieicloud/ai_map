# Spotfire.Dxp.Application.Interop Namespace

| Spotfire.Dxp.Application.Interop Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Application.Interopnamespace contains classes used to integrate TIBCO Spotfire with COM applications.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [AnalysisApplicationComView](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md) | Base class for all COM-views of the AnalysisApplication. A client that is automating TIBCO Spotfire via COM can load an instance of its automation class, which must be derived from AnalysisApplicationComView in the LoadViews(ILoadViewsContext) callback. |
|   | [ComWrapper](T_Spotfire_Dxp_Application_Interop_ComWrapper.md) | Wraps a COM object and provides support for calling late-bound methods on that object. |

## Interfaces

---

|   | Interface | Description |
| --- | --- | --- |
|   | [IAnalysisApplicationController](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationController.md) | Allows the AnalysisApplication to be controlled via COM. |
|   | [IAnalysisApplicationControllerCallback](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback.md) | The callbacks supported by the IAnalysisApplicationController. |
|   | [IExitContext](T_Spotfire_Dxp_Application_Interop_IExitContext.md) | The context argument for the Exited(IExitContext) callback. |
|   | [ILoadViewsContext](T_Spotfire_Dxp_Application_Interop_ILoadViewsContext.md) | The context argument for the LoadViews(ILoadViewsContext) callback. |
|   | [IStartContext](T_Spotfire_Dxp_Application_Interop_IStartContext.md) | The context argument for the Started(IStartContext) callback. |

## Delegates

---

|   | Delegate | Description |
| --- | --- | --- |
|   | [AnalysisApplicationComViewApplicationInteractor](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView_ApplicationInteractor.md) | Type of a method that interacts with the AnalysisApplication without returning a result. |
|   | [AnalysisApplicationComViewApplicationInteractorT](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView_ApplicationInteractor_1.md) | Type of a method that interacts with the AnalysisApplication and returns a result. |
