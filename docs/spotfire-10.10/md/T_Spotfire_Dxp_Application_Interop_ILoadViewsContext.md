# ILoadViewsContext Interface

| ILoadViewsContext Interface | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The context argument for the[LoadViews(ILoadViewsContext)](M_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback_LoadViews.md)callback.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)