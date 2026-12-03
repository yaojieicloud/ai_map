# PreferenceManager Class

| PreferenceManager Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Provides functionality to retrieve and set preferences for the currently logged on user.

            There is only one object of this type available in the application. This instance is registered as a top-level

            service and can be accessed through one of the service provider methods. New instances of this type cannot be created.
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessibleDedicatedThreadServiceSpotfire.Dxp.Framework.PreferencesPreferenceManagerNamespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetPreferenceT](M_Spotfire_Dxp_Framework_Preferences_PreferenceManager_GetPreference__1.md) | Gets a preference that has been registered with the framework. Note that a preference must always have been registered during the initialization phase of an add-in for it to be returned by this method. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [PreferenceExistsT](M_Spotfire_Dxp_Framework_Preferences_PreferenceManager_PreferenceExists__1.md) | Determines whether or not a preferences of type T exists, that is, has been registered with the framework. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[Spotfire.Dxp.Framework.PreferencesPreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)