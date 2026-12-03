# AnalysisApplicationComView Class

| AnalysisApplicationComView Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for all COM-views of the AnalysisApplication. A client that is automating Spotfire via COM

            can load an instance of its automation class, which must be derived fromAnalysisApplicationComViewin the[LoadViews(ILoadViewsContext)](M_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback_LoadViews.md)callback.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InteropAnalysisApplicationComViewNamespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ComVisibleAttribute(true)] [ClassInterfaceAttribute(ClassInterfaceType.None)] [GuidAttribute("8b9a5deb-deb8-11db-97f1-0011d8b1a5f4")] public abstract class AnalysisApplicationComView
```

The AnalysisApplicationComView type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [AnalysisApplicationComView](M_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView__ctor.md) | Initializes a new instance of the AnalysisApplicationComView class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InteractOnApplicationThread(AnalysisApplicationComViewApplicationInteractor)](M_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView_InteractOnApplicationThread.md) | Invokes the specified interactor with the AnalysisApplication instance on the application thread. Derived classes shall call this method with a suitable delegate to interact with the analysis application. |
|   | [InteractOnApplicationThreadT(AnalysisApplicationComViewApplicationInteractorT)](M_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView_InteractOnApplicationThread__1.md) | Invokes the specified interactor with the AnalysisApplication instance on the application thread. Derived classes shall call this method with a suitable delegate to interact with the analysis application. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)