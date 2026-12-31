
-- ----> DATABASE.
-- create database wipper_DB;
use wipper_DB;

-- ----> USERS.
create table if not exists `users` (
    `id` int not null AUTO_INCREMENT,
    `email` nvarchar(100) not null,
    `password` varchar(60) not null,

    constraint `PK_users` primary key (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8;