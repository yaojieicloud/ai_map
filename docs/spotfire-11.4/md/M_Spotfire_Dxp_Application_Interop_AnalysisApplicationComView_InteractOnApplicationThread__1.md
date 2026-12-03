# AnalysisApplicationComViewInteractOnApplicationThreadT Method (AnalysisApplicationComViewApplicationInteractorT)

| AnalysisApplicationComViewInteractOnApplicationThreadT Method (AnalysisApplicationComViewApplicationInteractorT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Invokes the specifiedinteractorwith the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)instance on the application thread. Derived classes shall call this method with a suitable

            delegate to interact with the analysis application.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AnalysisApplicationComView Class](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md)InteractOnApplicationThread Overload[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)