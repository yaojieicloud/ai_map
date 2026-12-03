# ILoadViewsContext Interface

| ILoadViewsContext Interface | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The context argument for the[LoadViews(ILoadViewsContext)](M_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback_LoadViews.md)callback.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)