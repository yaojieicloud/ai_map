# IAnalysisApplicationControllerCallbackLoadViews Method

| IAnalysisApplicationControllerCallbackLoadViews Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Called when COM-visible views can be loaded into the application. Each view must

            derive from[AnalysisApplicationComView](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md)and have a public

            constructor that takes the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)as an argument.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
void LoadViews( ILoadViewsContext context )
```

##### Parameters
contextType:[Spotfire.Dxp.Application.InteropILoadViewsContext](T_Spotfire_Dxp_Application_Interop_ILoadViewsContext.md)The context.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IAnalysisApplicationControllerCallback Interface](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)