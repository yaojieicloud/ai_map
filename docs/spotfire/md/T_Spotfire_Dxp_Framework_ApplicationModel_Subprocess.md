# Subprocess Class

| Subprocess Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a process started from the client or web-player server.Represents a service that gives the filename of a Subprocess or Subprocess32 executable

            that start with the same assambly binding as calling process.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelSubprocessNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class Subprocess : IDisposable
```

The Subprocess type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [Subprocess](M_Spotfire_Dxp_Framework_ApplicationModel_Subprocess__ctor.md) |   |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ExitCode](P_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_ExitCode.md) | Gets the exit code. |
|   | [HasExited](P_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_HasExited.md) | Gets a value indicating whether the associated process has been terminated. |
|   | [Process](P_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_Process.md) | Gets the Process object; this can be null |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting managed resources. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [Finalize](M_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_Finalize.md) | Finalizes an instance of the Subprocess class.(OverridesObjectFinalize.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Kill](M_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_Kill.md) | Kills the sub process. |
|   | [StartImpersonationSubprocess](M_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_StartImpersonationSubprocess.md) | Tries to start an impersonation process. |
|   | [StartNormalSubprocess(String, String, String)](M_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_StartNormalSubprocess_1.md) | Tries to start a subprocess via the Process class. |
|   | [StartNormalSubprocess(String, String, String, String)](M_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_StartNormalSubprocess.md) | Tries to start a subprocess via the Process class. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WaitForExit](M_Spotfire_Dxp_Framework_ApplicationModel_Subprocess_WaitForExit.md) | Waits for the sub process to exit. |
Top
## Remarks

---
The resone for this class is that under impersonation the .net Process class

            can not start a subprocess on the web-player. And the Process object can not get information

            about processes if it did not start the process.
## Version Information

---

##### 
Supported in: 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)