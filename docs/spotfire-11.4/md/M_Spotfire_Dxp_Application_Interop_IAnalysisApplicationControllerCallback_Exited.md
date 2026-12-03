# IAnalysisApplicationControllerCallbackExited Method

| IAnalysisApplicationControllerCallbackExited Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Called when the analysis application is exiting at the end of the exit phase.

            The receiver of this callback shall release resources associated with the COM 

            automation session.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IAnalysisApplicationControllerCallback Interface](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)