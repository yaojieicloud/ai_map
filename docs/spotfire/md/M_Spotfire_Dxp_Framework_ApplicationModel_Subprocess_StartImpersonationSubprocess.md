# SubprocessStartImpersonationSubprocess Method

| SubprocessStartImpersonationSubprocess Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to start an impersonation process.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static Subprocess StartImpersonationSubprocess( string fileName, string args, out string errorText )
```

##### Parameters
fileNameType:SystemStringThe path to the program to start.argsType:SystemStringThe arguments string to send to the subprocess.errorTextType:SystemStringIf no process can be started a non empty string with an error message will be returned.
##### Return Value
Type:[Subprocess](T_Spotfire_Dxp_Framework_ApplicationModel_Subprocess.md)A Subprocess object with a started process; otherwise null.
## Version Information

---

##### 
Supported in: 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Subprocess Class](T_Spotfire_Dxp_Framework_ApplicationModel_Subprocess.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)