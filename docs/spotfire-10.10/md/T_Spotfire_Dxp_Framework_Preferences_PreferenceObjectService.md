# PreferenceObjectService Class

| PreferenceObjectService Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Provides functionality to retrieve, add, and delete preference objects

            for the currently logged on user. There is only one object of this type

            available in the application. This instance is registered as a top-level

            service and can be accessed through one of the service provider methods.

            New instances of this type cannot be created.
A preference object defines a value that can be set as a preference. All preference objects are ordered in preference classes which defines categories of preference values.

Preference objects created through this service, are cached locally on the computer until synchronized with the server, at which point the settings are written to the server. The synchronization procedure is automatically managed, but doing so requires the application to be connected to the server.

When this service is initialized during application start-up, it will synchronize with the server to download new preference objects that may have been added for the currently logged on user. This, again, requires a connection to the server.

## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessibleDedicatedThreadServiceSpotfire.Dxp.Framework.PreferencesPreferenceObjectServiceNamespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class PreferenceObjectService : DedicatedThreadService
```

The PreferenceObjectService type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_Add__1.md) | Adds a PreferenceObjectT to the current user's personal defined set of objects. The added object will be stored locally until synchronized with the server, which occurs immediately if the application is connected to the server, or at the next login if it is not. Note that the preference object being added must be globally unique identified by its class and its name. If an object with the same name already has been added, the object is only added to the local cache and never synchronized with the server. |
|   | [AddApplicationDefaultT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_AddApplicationDefault__1.md) | Adds a PreferenceObjectT as the application default preference object. |
|   | [ApplyChangesT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_ApplyChanges__1.md) | Applies changes made to a PreferenceObjectT in the current users own defined set of preference objects. Note that this call requires the object to have previously been added to the user's preferences. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [Exists](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_Exists.md) | Checks whether or not a preference object exists. |
|   | [ExportPreferenceObjectT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_ExportPreferenceObject__1.md) | Persists a PreferenceObjectT to file. Note that the Preference Object will not be added to the current user's set of object by calling this method; it will only be stored to file. The export mechanism is based on the .Net XML serialization and therefore it is required of type T to implement all prerequisites for such serialization to be possible. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [FindT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_Find__1.md) | Finds the one and only PreferenceObjectT in the class defined by className that has the same value as value and the id as objectId. If no such object is not found, the first object in the class that has the same value as T will be returned even if it doesn't have the same id as objectId. If no object with the same value as T is found, a default object defined for the class will be returned. |
|   | [FindAllT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_FindAll__1.md) | Finds all Preference Objects in the class defined by className that have the same value as value and returns the identifiers of the objects found. Note that it is very important for the type T to override the Equals(Object) method with an appropriate implementation, since that implementation alone affects the objects will match the given search condition object, value. |
|   | [GetAllObjectNames](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_GetAllObjectNames.md) | Gets the names of all preference objects for the Preference Class given by className, including the application default object. |
|   | [GetDefaultObjectNameT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_GetDefaultObjectName__1.md) | Gets the name of the default PreferenceObjectT (user, group, or application default) for the class defined by preferenceClassName. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_GetObject__1.md) | Gets one specific PreferenceObjectT with the identity defined by objectId. The retrieval is performed according to the following sets of rules: If the requested preference object is found, return it.Else, if there is a user defined default object, return it.Else, if there is a group level defined default object, return it. If the user is a member of more than one group, an individual group order determines which default preference object to use. Else, if there is an application default object, return it.Else, throw exception. |
|   | [GetObjectsT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_GetObjects__1.md) | Gets all preference objects of a specified class defined by className. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RemoveT](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_Remove__1.md) | Removes a preference object from the current users own defined set of objects. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[Spotfire.Dxp.Framework.PreferencesPreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)[Spotfire.Dxp.Framework.PreferencesPreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)