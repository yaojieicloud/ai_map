# LibraryException Constructor

| LibraryException Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md)class.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected LibraryException( SerializationInfo info, StreamingContext context )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoTheSerializationInfothat holds the serialized object data about the exception being thrown.contextType:System.Runtime.SerializationStreamingContextTheStreamingContextthat contains contextual information about the source or destination.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| SerializationException | The class name is null orHResultis zero (0). |
| ArgumentNullException | The info parameter is null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryException Class](T_Spotfire_Dxp_Framework_Library_LibraryException.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)