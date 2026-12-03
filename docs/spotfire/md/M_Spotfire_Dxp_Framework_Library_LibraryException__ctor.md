# LibraryException Constructor

| LibraryException Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md)class.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryException Class](T_Spotfire_Dxp_Framework_Library_LibraryException.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)