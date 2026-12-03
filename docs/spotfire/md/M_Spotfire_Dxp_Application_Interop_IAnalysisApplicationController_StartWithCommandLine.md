# IAnalysisApplicationControllerStartWithCommandLine Method

| IAnalysisApplicationControllerStartWithCommandLine Method | Spotfire 15.1 API Reference |
| --- | --- |
Starts the analysis application with the a command line.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
void StartWithCommandLine( Object callback, string commandLine )
```

##### Parameters
callbackType:SystemObjectAn object with callback methods. Shall implement[IAnalysisApplicationControllerCallback](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationControllerCallback.md).commandLineType:SystemStringA string representing a command line. 

            For information on command line parameters, see http://stn.spotfire.com/stn/Extend/CommandLineParameters.aspx.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IAnalysisApplicationController Interface](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationController.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)