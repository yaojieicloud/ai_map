# SubprocessStartNormalSubprocess Method (String, String, String, String)

| SubprocessStartNormalSubprocess Method (String, String, String, String) | Spotfire 15.1 API Reference |
| --- | --- |
Tries to start a subprocess  via the Process class.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static Subprocess StartNormalSubprocess( string command, string fileName, string args, out string errorText )
```

##### Parameters
commandType:SystemStringA command to use to start the process. If null or empty, the fileName argument is assumed to be an executable.fileNameType:SystemStringThe path to the program to start.argsType:SystemStringThe arguments string to send to the subprocess.errorTextType:SystemStringIf no process can be started an non empty string with an error message will be returned.
##### Return Value
Type:[Subprocess](T_Spotfire_Dxp_Framework_ApplicationModel_Subprocess.md)A Subprocess object with a started process; otherwise null.
## Remarks

---
It is upto the user of this class to test if a normal subprocess can be used.
## Version Information

---

##### 
Supported in: 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Subprocess Class](T_Spotfire_Dxp_Framework_ApplicationModel_Subprocess.md)StartNormalSubprocess Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)