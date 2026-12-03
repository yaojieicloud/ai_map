# IAnalysisApplicationControllerStartWithCommandLine Method

| IAnalysisApplicationControllerStartWithCommandLine Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Starts the analysis application with the a command line.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IAnalysisApplicationController Interface](T_Spotfire_Dxp_Application_Interop_IAnalysisApplicationController.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)