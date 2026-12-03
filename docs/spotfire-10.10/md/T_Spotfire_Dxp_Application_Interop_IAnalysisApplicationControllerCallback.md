# IAnalysisApplicationControllerCallback Interface

| IAnalysisApplicationControllerCallback Interface | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The callbacks supported by the[IAnalysisApplicationController](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationController.md).Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ComVisibleAttribute(true)] [InterfaceTypeAttribute(ComInterfaceType.InterfaceIsIUnknown)] [GuidAttribute("8b9a5de2-deb8-11db-97f1-0011d8b1a5f4")] public interface IAnalysisApplicationControllerCallback
```

The IAnalysisApplicationControllerCallback type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Exited](M_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback_Exited.md) | Called when the analysis application is exiting at the end of the exit phase. The receiver of this callback shall release resources associated with the COM automation session. |
|   | [LoadViews](M_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback_LoadViews.md) | Called when COM-visible views can be loaded into the application. Each view must derive from AnalysisApplicationComView and have a public constructor that takes the AnalysisApplication as an argument. |
|   | [Started](M_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback_Started.md) | Called when the analysis application has started. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)