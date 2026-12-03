# IAnalysisApplicationControllerCallbackLoadViews Method

| IAnalysisApplicationControllerCallbackLoadViews Method | Spotfire 15.1 API Reference |
| --- | --- |
Called when COM-visible views can be loaded into the application. Each view must

            derive from[AnalysisApplicationComView](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md)and have a public

            constructor that takes the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)as an argument.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IAnalysisApplicationControllerCallback Interface](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)