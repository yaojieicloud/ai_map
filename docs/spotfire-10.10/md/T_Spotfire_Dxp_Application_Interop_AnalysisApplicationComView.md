# AnalysisApplicationComView Class

| AnalysisApplicationComView Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for all COM-views of the AnalysisApplication. A client that is automating TIBCO Spotfire via COM

            can load an instance of its automation class, which must be derived fromAnalysisApplicationComViewin the[LoadViews(ILoadViewsContext)](M_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback_LoadViews.md)callback.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InteropAnalysisApplicationComViewNamespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InteractOnApplicationThread(AnalysisApplicationComViewApplicationInteractor)](M_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView_InteractOnApplicationThread.md) | Invokes the specified interactor with the AnalysisApplication instance on the application thread. Derived classes shall call this method with a suitable delegate to interact with the analysis application. |
|   | [InteractOnApplicationThreadT(AnalysisApplicationComViewApplicationInteractorT)](M_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView_InteractOnApplicationThread__1.md) | Invokes the specified interactor with the AnalysisApplication instance on the application thread. Derived classes shall call this method with a suitable delegate to interact with the analysis application. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)