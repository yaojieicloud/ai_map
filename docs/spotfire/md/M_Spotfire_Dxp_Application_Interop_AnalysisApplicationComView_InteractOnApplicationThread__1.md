# AnalysisApplicationComViewInteractOnApplicationThreadT Method (AnalysisApplicationComViewApplicationInteractorT)

| AnalysisApplicationComViewInteractOnApplicationThreadT Method (AnalysisApplicationComViewApplicationInteractorT) | Spotfire 15.1 API Reference |
| --- | --- |
Invokes the specifiedinteractorwith the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)instance on the application thread. Derived classes shall call this method with a suitable

            delegate to interact with the analysis application.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplicationComView Class](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md)InteractOnApplicationThread Overload[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)