# ILoadViewsContext Interface

| ILoadViewsContext Interface | Spotfire 15.1 API Reference |
| --- | --- |
The context argument for the[LoadViews(ILoadViewsContext)](M_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback_LoadViews.md)callback.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ComVisibleAttribute(true)] [InterfaceTypeAttribute(ComInterfaceType.InterfaceIsIUnknown)] [GuidAttribute("8b9a5de5-deb8-11db-97f1-0011d8b1a5f4")] public interface ILoadViewsContext
```

The ILoadViewsContext type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateObject](M_Spotfire_Dxp_Application_Interop_ILoadViewsContext_CreateObject.md) | Creates and returns an object of the specified assembly qualified type. The type must derive from AnalysisApplicationComView and have a public constructor that takes the AnalysisApplication as an argument. |
|   | [CreateObjectFrom](M_Spotfire_Dxp_Application_Interop_ILoadViewsContext_CreateObjectFrom.md) | Creates and returns an object of the specified type, in the assembly specified by codeBase. The type must derive from AnalysisApplicationComView and have a public constructor that takes the AnalysisApplication as an argument. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)