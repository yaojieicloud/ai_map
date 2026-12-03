# PreferenceManager Class

| PreferenceManager Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides functionality to retrieve and set preferences for the currently logged on user.

            There is only one object of this type available in the application. This instance is registered as a top-level

            service and can be accessed through one of the service provider methods. New instances of this type cannot be created.
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessibleDedicatedThreadServiceSpotfire.Dxp.Framework.PreferencesPreferenceManagerNamespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class PreferenceManager : DedicatedThreadService, IDisposable
```

The PreferenceManager type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Enabled](P_Spotfire_Dxp_Framework_Preferences_PreferenceManager_Enabled.md) | Obsolete.Gets whether or not the use of preferences is enabled. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Framework_Preferences_PreferenceManager_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting unmanaged resources. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetPreferenceT](M_Spotfire_Dxp_Framework_Preferences_PreferenceManager_GetPreference__1.md) | Gets a preference that has been registered with the framework. Note that a preference must always have been registered during the initialization phase of an add-in for it to be returned by this method. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [PreferenceExistsT](M_Spotfire_Dxp_Framework_Preferences_PreferenceManager_PreferenceExists__1.md) | Determines whether or not a preferences of type T exists, that is, has been registered with the framework. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[Spotfire.Dxp.Framework.PreferencesPreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)