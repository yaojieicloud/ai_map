# SubprocessServiceStartSubprocess Method (Type, TupleString, Boolean, IEnumerableString, Boolean, String)

| SubprocessServiceStartSubprocess Method (Type, TupleString, Boolean, IEnumerableString, Boolean, String) | Spotfire 15.1 API Reference |
| --- | --- |
Tries to start a subprocess.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Subprocess StartSubprocess( Type typeToCreate, Tuple<string, bool> assemblyResolvePath, IEnumerable<string> args, bool redirectOutput, out string errorText )
```

##### Parameters
typeToCreateType:SystemTypeThe type to create an instance of in the subprocess.assemblyResolvePathType:SystemTupleString,BooleanA tuple containing he path to the folder where the assemblies are located that should be used in the sub-process,

            and a bool indicting if sub-folders should be searched or not.argsType:System.Collections.GenericIEnumerableStringThe arguments to pass to the instance.redirectOutputType:SystemBooleanif set totrue[redirect output], this only works when the subprocess uses the Process class.errorTextType:SystemStringIf no process can be started an none empty string with an error message will be returned.
##### Return Value
Type:[Subprocess](T_Spotfire_Dxp_Framework_ApplicationModel_Subprocess.md)A Process object; if the subprocess did start 

            the Process object is connected to the running process; otherwise null is returned.
## Version Information

---

##### 
Supported in: 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SubprocessService Class](T_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService.md)StartSubprocess Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)