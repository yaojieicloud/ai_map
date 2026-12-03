# PreferenceObjectServiceExportPreferenceObjectT Method

| PreferenceObjectServiceExportPreferenceObjectT Method | Spotfire 15.1 API Reference |
| --- | --- |
Persists a[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)to file. 

            Note that the Preference Object will not be added to the current

            user's set of object by calling this method;

            it will only be stored to file.
The export mechanism is based on the .Net XML serialization and therefore it is required of type T to implement all prerequisites for such serialization to be possible.
Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static void ExportPreferenceObject<T>( string filePath, string preferenceClassName, string preferenceObjectName, T preferenceObjectValue )
```

##### Parameters
filePathType:SystemStringA full path to the location to which the Preference Object is to be 

            saved. Note that exceptions will be thrown if the path is not valid 

            or if it is not possible to save the file to that location for some 

            reason.preferenceClassNameType:SystemStringThe Name of Preference Class to store thepreferenceObjectValueunder.preferenceObjectNameType:SystemStringThe Name of Preference Object to save.preferenceObjectValueType:TThe Value of Preference Object to save.
##### Type Parameters
TThe type of the Preference Object value. It is required of the type

            to be serializable.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IffilePath,preferenceClassNameorpreferenceObjectNameisnullor empty. |
| ArgumentNullException | IfpreferenceObjectValueisnull. |
| IOException | If the file could not be created. |
| SerializationException | If the Preference Object could not be serialized to file. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)