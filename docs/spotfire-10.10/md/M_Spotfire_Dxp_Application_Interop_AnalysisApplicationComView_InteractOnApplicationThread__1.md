# AnalysisApplicationComViewInteractOnApplicationThreadT Method (AnalysisApplicationComViewApplicationInteractorT)

| AnalysisApplicationComViewInteractOnApplicationThreadT Method (AnalysisApplicationComViewApplicationInteractorT) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Invokes the specifiedinteractorwith the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)instance on the application thread. Derived classes shall call this method with a suitable

            delegate to interact with the analysis application.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected T InteractOnApplicationThread<T>( AnalysisApplicationComViewApplicationInteractor<T> interactor )
```

##### Parameters
interactorType:[Spotfire.Dxp.Application.InteropAnalysisApplicationComViewApplicationInteractor](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView_ApplicationInteractor_1.md)TThe interactor.
##### Type Parameters
T
##### Return Value
Type:T
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplicationComView Class](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md)InteractOnApplicationThread Overload[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)