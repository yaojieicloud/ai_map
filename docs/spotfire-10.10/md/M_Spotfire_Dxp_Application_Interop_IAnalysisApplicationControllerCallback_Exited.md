# IAnalysisApplicationControllerCallbackExited Method

| IAnalysisApplicationControllerCallbackExited Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Called when the analysis application is exiting at the end of the exit phase.

            The receiver of this callback shall release resources associated with the COM 

            automation session.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
void Exited( IExitContext context )
```

##### Parameters
contextType:[Spotfire.Dxp.Application.InteropIExitContext](T_Spotfire_Dxp_Application_Interop_IExitContext.md)The context.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IAnalysisApplicationControllerCallback Interface](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)