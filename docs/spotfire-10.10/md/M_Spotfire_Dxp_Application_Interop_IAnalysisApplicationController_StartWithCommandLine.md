# IAnalysisApplicationControllerStartWithCommandLine Method

| IAnalysisApplicationControllerStartWithCommandLine Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Starts the analysis application with the a command line.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IAnalysisApplicationController Interface](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationController.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)