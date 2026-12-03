# SubprocessService Class

| SubprocessService Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a service that gives the filename of a Subprocess or Subprocess32 executable

            that start with the same assembly binding as calling process.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelSubprocessServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class SubprocessService : IDisposable
```

The SubprocessService type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [SubprocessService(String)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService__ctor_2.md) | Initializes a new instance of the SubprocessService class. This instance is used as a test object for the subprocess. |
|   | [SubprocessService(ModulesService)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService__ctor.md) | Initializes a new instance of the SubprocessService class. |
|   | [SubprocessService(ModulesService, IEnumerableString, String)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService__ctor_1.md) | Initializes a new instance of the SubprocessService class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Available](P_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_Available.md) | Gets a value indicating whether the Subprocess functionality is available. |
|   | [Subprocess32FileName](P_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_Subprocess32FileName.md) | Gets the path of the Subprocess32 program if it is available; otherwise an empty string is returned. |
|   | [SubProcessCommand](P_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_SubProcessCommand.md) | Gets the command that should be used to start the SubProcess. If null or empty, the SubProcess file itself is expected to be executable. |
|   | [SubprocessFileName](P_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_SubprocessFileName.md) | Gets the path of the Subprocess program if it is available; otherwise an empty string is returned. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_Dispose.md) | Dispose with destructor |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [StartSubprocess(String, String)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_StartSubprocess.md) | Tries to start a subprocess. |
|   | [StartSubprocess(Type, IEnumerableString, Boolean, String)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_StartSubprocess_1.md) | Tries to start a subprocess. |
|   | [StartSubprocess(Type, TupleString, Boolean, IEnumerableString, Boolean, String)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_StartSubprocess_2.md) | Tries to start a subprocess. |
|   | [StartSubprocess32(String, String)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_StartSubprocess32.md) | Tries to start a subprocess in 32-bit mode. |
|   | [StartSubprocess32(Type, IEnumerableString, String)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_StartSubprocess32_1.md) | Tries to start a subprocess in 32-bit mode. |
|   | [StartSubprocess32(Type, TupleString, Boolean, IEnumerableString, String)](M_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService_StartSubprocess32_2.md) | Tries to start a subprocess in 32-bit mode. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)